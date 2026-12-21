# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import email
import io
import re

import pytest

from accelbyte_sdk.core.cache.noop_cache import NoOpCache
from accelbyte_sdk.core.http.http_request_builder import HttpRequestBuilder
from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
from accelbyte_sdk.core.types import FilePart
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result

URL = "https://api.example.com/upload"


class FakeClient(HttpClient):
    def __init__(self, results=None):
        self.requests = []
        self._results = list(results or [])

    async def send(self, request):
        self.requests.append(request)
        if self._results:
            return self._results.pop(0)
        return Result.success(HttpResponse(status_code=200, headers={}, body=b"ok"))

    async def aclose(self):
        pass


def _b(client):
    return HttpRequestBuilder(client, None, None, NoOpCache(), NoOpDebugger())


def _parse(request):
    ctype = request.headers["Content-Type"]
    raw = b"Content-Type: " + ctype.encode() + b"\r\n\r\n" + request.body
    msg = email.message_from_bytes(raw)
    return [(p.get_param("name", header="content-disposition"),
             p.get_filename(), p.get_content_type() if p.get_filename() else None,
             p.get_payload(decode=True)) for p in msg.get_payload()]


async def test_file_and_text_fields_parse_back():
    c = FakeClient()
    r = await _b(c).post(URL).with_form_data({"name": "x", "n": 3}) \
        .with_multipart_file("file", FilePart.from_bytes(b"\x00\x01abc", "a.json")).execute()
    assert r.is_ok()
    req = c.requests[0]
    assert req.headers["Content-Type"].startswith("multipart/form-data; boundary=----AccelByteSdk")
    parts = _parse(req)
    assert parts == [("name", None, None, b"x"), ("n", None, None, b"3"),
                     ("file", "a.json", "application/json", b"\x00\x01abc")]


async def test_exact_bytes(monkeypatch):
    import accelbyte_sdk.core.http.http_request_builder as m
    monkeypatch.setattr(m.uuid, "uuid4", lambda: type("U", (), {"hex": "ff"})())
    c = FakeClient()
    await _b(c).post(URL).with_form_data({"a": "1\n"}) \
        .with_multipart_file("f", FilePart.from_bytes(b"D", "x.bin", "text/plain")).execute()
    bd = "----AccelByteSdkff"
    assert c.requests[0].body == (
        f'--{bd}\r\nContent-Disposition: form-data; name="a"\r\n\r\n1\n\r\n'
        f'--{bd}\r\nContent-Disposition: form-data; name="f"; filename="x.bin"\r\n'
        f'Content-Type: text/plain\r\n\r\nD\r\n--{bd}--\r\n').encode()


async def test_four_files_in_order_and_repeated_field():
    c = FakeClient()
    b = _b(c).post(URL)
    for i in range(4):
        b = b.with_multipart_file("files" if i < 2 else f"f{i}", FilePart.from_bytes(bytes([65 + i]), f"{i}.txt"))
    await b.execute()
    assert [(p[0], p[3]) for p in _parse(c.requests[0])] == [
        ("files", b"A"), ("files", b"B"), ("f2", b"C"), ("f3", b"D")]


async def test_content_type_defaults():
    c = FakeClient()
    await _b(c).post(URL) \
        .with_multipart_file("a", FilePart.from_bytes(b"1", "x.png")) \
        .with_multipart_file("b", FilePart.from_bytes(b"2", "x.unknownext")) \
        .with_multipart_file("c", FilePart.from_bytes(b"3")).execute()
    parts = _parse(c.requests[0])
    assert [p[2] for p in parts] == ["image/png", "application/octet-stream", "application/octet-stream"]
    assert parts[2][1] == "c"  # file name defaults to the field name


async def test_caller_content_type_replaced():
    c = FakeClient()
    await _b(c).post(URL).with_header("content-type", "application/json") \
        .with_multipart_file("f", FilePart.from_bytes(b"1", "a.txt")).execute()
    h = c.requests[0].headers
    assert [k for k in h if k.lower() == "content-type"] == ["Content-Type"]
    assert h["Content-Type"].startswith("multipart/form-data; boundary=")


async def test_multipart_wins_over_json():
    c = FakeClient()
    await _b(c).post(URL).with_json_body({"a": 1}) \
        .with_multipart_file("f", FilePart.from_bytes(b"1", "a.txt")).execute()
    assert b'"a": 1' not in c.requests[0].body
    assert c.requests[0].headers["Content-Type"].startswith("multipart/form-data")


async def test_names_sanitized():
    c = FakeClient()
    await _b(c).post(URL).with_multipart_file(
        'fi"e\\l\r\nd', FilePart.from_bytes(b"1", 'a"b\\c\r\n\0.txt')).execute()
    body = c.requests[0].body
    assert b'name="fi\\"e\\\\ld"; filename="a\\"b\\\\c.txt"' in body
    assert body.count(b"\r\n") == 6  # no injected line breaks


async def test_content_type_cannot_inject():
    c = FakeClient()
    await _b(c).post(URL).with_multipart_file(
        "f", FilePart.from_bytes(b"1", "a", "text/plain\r\nX-Evil: 1")).execute()
    body = c.requests[0].body
    assert b"Content-Type: text/plainX-Evil: 1\r\n" in body
    assert b"\r\nX-Evil" not in body


async def test_cap_exceeded_sends_nothing():
    c = FakeClient()
    r = await _b(c).post(URL).with_max_upload_bytes(4) \
        .with_multipart_file("f", FilePart.from_bytes(b"12345", "a")).execute()
    assert r.is_err()
    assert r.err.kind() == ErrorKind.CONFIG_ERROR
    assert r.err.message() == "upload exceeds the limit of 4 bytes"
    assert c.requests == []


async def test_exactly_at_cap_passes_and_text_counts():
    # text part: 1 (name) + 200 + 2 (UTF-8 value); file part: 1 + 1 (file name) + 200 + 3 data
    cap = (1 + 200 + 2) + (1 + 1 + 200 + 3)
    c = FakeClient()
    r = await _b(c).post(URL).with_max_upload_bytes(cap).with_form_data({"t": "\u00e9"}) \
        .with_multipart_file("f", FilePart.from_bytes(b"123", "a")).execute()
    assert r.is_ok() and len(c.requests) == 1
    c2 = FakeClient()
    r = await _b(c2).post(URL).with_max_upload_bytes(cap - 1).with_form_data({"t": "\u00e9"}) \
        .with_multipart_file("f", FilePart.from_bytes(b"123", "a")).execute()
    assert r.is_err() and c2.requests == []


async def test_many_empty_parts_hit_cap_and_count_limit():
    c = FakeClient()
    b = _b(c).post(URL).with_max_upload_bytes(1000)
    for _ in range(6):
        b = b.with_multipart_file("f", FilePart.from_bytes(b"", "a"))
    r = await b.execute()
    assert r.is_err() and c.requests == []
    b = _b(c).post(URL)
    for _ in range(10_001):
        b = b.with_multipart_file("f", FilePart.from_bytes(b""))
    r = await b.execute()
    assert r.is_err() and "parts" in r.err.message() and c.requests == []


@pytest.mark.parametrize("name,part", [
    ("f", "text"), ("f", None), ("", FilePart.from_bytes(b"1")), (None, FilePart.from_bytes(b"1")),
    ("f", FilePart("text")), ("f", FilePart(memoryview(b"1"))), ("f", FilePart(None)),
])
async def test_bad_inputs_give_failed_result(name, part):
    c = FakeClient()
    r = await _b(c).post(URL).with_multipart_file(name, part).execute()
    assert r.is_err() and r.err.kind() == ErrorKind.CONFIG_ERROR and c.requests == []


async def test_lone_surrogate_gives_failed_result():
    c = FakeClient()
    r = await _b(c).post(URL).with_form_data({"t": "\ud800"}) \
        .with_multipart_file("f", FilePart.from_bytes(b"1", "a")).execute()
    assert r.is_err() and r.err.kind() == ErrorKind.CONFIG_ERROR and c.requests == []
    r = await _b(c).post(URL).with_multipart_file("f", FilePart.from_bytes(b"1", "a\ud800")).execute()
    assert r.is_err() and c.requests == []


def test_max_upload_bytes_must_be_positive():
    with pytest.raises(ValueError):
        _b(FakeClient()).with_max_upload_bytes(0)


async def test_retry_replays_identical_body():
    transport = Result.success(HttpResponse(status_code=503, headers={}, body=b""))
    c = FakeClient([transport])
    r = await _b(c).post(URL).with_retry(ExponentialRetry(max_attempts=3, base_delay=0.001, cap=0.01, jitter=0.0)) \
        .with_retry_non_idempotent().with_multipart_file("f", FilePart.from_bytes(b"1", "a")).execute()
    assert r.is_ok()
    assert len(c.requests) == 2
    assert c.requests[0].body == c.requests[1].body
    assert c.requests[0].headers["Content-Type"] == c.requests[1].headers["Content-Type"]


async def test_urlencoded_and_json_unchanged():
    c = FakeClient()
    await _b(c).post(URL).with_form_data({"a": "b c"}).execute()
    assert c.requests[0].body == b"a=b+c"
    assert c.requests[0].headers["Content-Type"] == "application/x-www-form-urlencoded"
    await _b(c).post(URL).with_json_body({"a": 1}).execute()
    assert c.requests[1].headers["Content-Type"] == "application/json"


def test_from_path_and_bounds(tmp_path):
    p = tmp_path / "f.txt"
    p.write_bytes(b"hello")
    fp = FilePart.from_path(p)
    assert (fp.data, fp.file_name) == (b"hello", "f.txt")
    with pytest.raises(ValueError, match="file exceeds the upload limit of 4 bytes"):
        FilePart.from_path(p, max_bytes=4)
    assert FilePart.from_path(p, max_bytes=5).data == b"hello"


def test_from_stream_bounded_and_not_closed():
    class Counting(io.BytesIO):
        read_total = 0

        def read(self, n=-1):
            d = super().read(n)
            Counting.read_total += len(d)
            return d

    s = Counting(b"x" * 100)
    with pytest.raises(ValueError, match="file exceeds the upload limit of 10 bytes"):
        FilePart.from_stream(s, max_bytes=10)
    assert Counting.read_total == 11
    assert not s.closed
    assert FilePart.from_stream(io.BytesIO(b"abc"), "n", "t/x", max_bytes=3).data == b"abc"


def test_log_placeholder_hides_content():
    body = b'--b\r\nContent-Disposition: form-data; name="password"\r\n\r\nhunter2\r\n--b--\r\n'
    out = LogRedactor().body(body, url=URL, content_type="multipart/form-data; boundary=b")
    assert out == f"<{len(body)} bytes, multipart/form-data>"
    assert "hunter2" not in out


class OneByteStream:
    def __init__(self, data):
        self._data, self.read_total = data, 0

    def read(self, n=-1):
        d = self._data[:1]
        self._data = self._data[1:]
        self.read_total += len(d)
        return d


def test_short_reads_are_looped():
    assert FilePart.from_stream(OneByteStream(b"abcdef"), max_bytes=10).data == b"abcdef"
    s = OneByteStream(b"x" * 100)
    with pytest.raises(ValueError, match="file exceeds the upload limit of 5 bytes"):
        FilePart.from_stream(s, max_bytes=5)
    assert s.read_total == 6


def test_repr_hides_data_and_password():
    assert "SECRETBYTES" not in repr(FilePart.from_bytes(b"SECRETBYTES", "a"))
    from accelbyte_sdk.core.types.http_request import HttpRequest
    req = HttpRequest("POST", URL, {"Authorization": "Bearer tok"}, b"password=hunter2")
    out = repr(req)
    assert "hunter2" not in out and "tok" not in out and "<16 bytes>" in out and "Authorization" in out
    assert req == HttpRequest("POST", URL, {"Authorization": "Bearer tok"}, b"password=hunter2")


def test_max_bytes_must_be_positive_for_readers(tmp_path):
    p = tmp_path / "f"
    p.write_bytes(b"")
    for bad in (0, -1):
        with pytest.raises(ValueError):
            FilePart.from_path(p, max_bytes=bad)
        with pytest.raises(ValueError):
            FilePart.from_stream(io.BytesIO(b""), max_bytes=bad)
