# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Unit tests for the log redaction unit (Settings-Spec section 5, Body logging and redaction)."""

from __future__ import annotations

import json

import pytest

from accelbyte_sdk.core.http.log_redaction import BODY_LIMIT, LogRedactor

JSON = "application/json"
FORM = "application/x-www-form-urlencoded"
API = "https://api.example.test"


# ── Headers ───────────────────────────────────────────────────────────────────

@pytest.mark.parametrize(
    "name,value,expected",
    [
        ("Authorization", "Bearer abc.def", "Bearer ***"),
        ("authorization", "bearer lower", "Bearer ***"),
        ("Authorization", "Basic dXNlcjpwYXNz", "Basic ***"),
        ("Authorization", "Digest realm=x", "***"),
        ("Authorization", "rawtokenwithoutscheme", "***"),
        ("Proxy-Authorization", "Basic abc", "***"),
        ("COOKIE", "session=abc", "***"),
        ("Set-Cookie", "sid=abc; Path=/", "***"),
        ("X-Api-Key", "k123", "***"),
        ("x-auth-token", "t123", "***"),
        ("Content-Type", "application/json", "application/json"),
        ("X-Amzn-Trace-Id", "Root=1-67f3a2b1-0123", "Root=1-67f3a2b1-0123"),
    ],
)
def test_header_redaction(name, value, expected):
    assert LogRedactor().header(name, value) == expected


def test_request_and_response_headers_redacted():
    red = LogRedactor()
    assert red.request_headers({"Authorization": "Bearer X", "Accept": "a"}) == [
        ("Authorization", "Bearer ***"),
        ("Accept", "a"),
    ]
    assert red.response_headers({"Set-Cookie": ["a=1", "b=2"], "X-Ok": ["1"]}) == (
        "Set-Cookie=***, X-Ok=1"
    )


# ── URLs ──────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize(
    "name",
    [
        "access_token", "refresh_token", "id_token", "token", "code", "code_verifier",
        "client_secret", "password", "api_key", "signature",
    ],
)
def test_sensitive_query_values_masked(name):
    out = LogRedactor().url(f"{API}/v1/x?keep=1&{name}=MARKVALUE&after=2")
    assert "MARKVALUE" not in out
    assert f"{name}=***" in out
    assert "keep=1" in out and "after=2" in out


def test_fragment_dropped_and_userinfo_masked():
    out = LogRedactor().url("https://user:MARKPW@api.example.test/a?x=1#MARKFRAG")
    assert "MARKPW" not in out and "MARKFRAG" not in out
    assert out == "https://***@api.example.test/a?x=1"


def test_plain_url_unchanged():
    assert LogRedactor().url(f"{API}/v1/items?page=2") == f"{API}/v1/items?page=2"


def test_message_replaces_raw_url_and_masks_free_text():
    red = LogRedactor()
    url = f"{API}/x?access_token=MARKAT"
    msg = f"connect failed for {url} (token=MARKT)"
    out = red.message(msg, url=url)
    assert "MARKAT" not in out and "MARKT" not in out
    assert f"{API}/x?access_token=***" in out


# ── JSON bodies ───────────────────────────────────────────────────────────────

def test_json_nested_and_arrays_masked_key_normalised():
    body = json.dumps({
        "user": {"emailAddress": "a@b.c", "profile": {"displayName": "Ann"}},
        "items": [{"clientSecret": "s1"}, {"ok": "yes", "nested": [{"Access-Token": "t1"}]}],
        "Client_Secret": "s2",
        "keep": "visible",
    }).encode()
    out = json.loads(LogRedactor().body(body, url=f"{API}/x", content_type=JSON))
    assert out == {
        "user": {"emailAddress": "***", "profile": {"displayName": "***"}},
        "items": [{"clientSecret": "***"}, {"ok": "yes", "nested": [{"Access-Token": "***"}]}],
        "Client_Secret": "***",
        "keep": "visible",
    }


def test_json_plus_suffix_content_type_is_logged():
    body = b'{"token": "T"}'
    out = LogRedactor().body(body, url=f"{API}/x", content_type="application/problem+json; charset=utf-8")
    assert out == '{"token": "***"}'


def test_json_masking_of_non_string_values_and_nulls():
    out = LogRedactor().body(b'{"otp": 123456, "mfaCode": null}', url=f"{API}/x", content_type=JSON)
    assert json.loads(out) == {"otp": "***", "mfaCode": "***"}


def test_unparsable_json_is_unparsed_never_raw():
    out = LogRedactor().body(b'{"password": "MARKRAW"', url=f"{API}/x", content_type=JSON)
    assert out == "<22 bytes, unparsed>"
    assert "MARKRAW" not in out


def test_invalid_utf8_json_is_unparsed():
    raw = b'{"a": "\xff"}'
    out = LogRedactor().body(raw, url=f"{API}/x", content_type=JSON)
    assert out == f"<{len(raw)} bytes, unparsed>"


# ── Form bodies ───────────────────────────────────────────────────────────────

def test_form_body_masks_keys_including_percent_encoded():
    body = b"grant_type=password&Password=MARKP&client%5Fsecret=MARKCS&username=bob&code"
    out = LogRedactor().body(body, url=f"{API}/x", content_type=FORM)
    assert "MARKP" not in out and "MARKCS" not in out
    assert out == "grant_type=password&Password=***&client%5Fsecret=***&username=***&code=***"


def test_form_extra_redact_key():
    out = LogRedactor(["xMarker"]).body(b"x_marker=MARKX&a=1", url=f"{API}/x", content_type=FORM)
    assert out == "x_marker=***&a=1"


# ── Content types and endpoints ───────────────────────────────────────────────

def test_other_content_type_logged_as_size_only():
    out = LogRedactor().body(b"\x89PNG....", url=f"{API}/x", content_type="image/png")
    assert out == "<8 bytes, image/png>"


def test_multipart_is_size_only():
    out = LogRedactor().body(b"--b\r\n", url=f"{API}/x", content_type="multipart/form-data; boundary=b")
    assert out == "<5 bytes, multipart/form-data>"


def test_missing_content_type_is_size_only():
    assert LogRedactor().body(b"abc", url=f"{API}/x", content_type=None) == "<3 bytes, none>"


@pytest.mark.parametrize("path", ["/iam/v3/oauth/token", "/iam/v3/public/logout", "/OAuth/x"])
def test_oauth_and_logout_bodies_never_logged(path):
    raw = b'{"password": "MARKO"}'
    out = LogRedactor().body(raw, url=f"{API}{path}", content_type=JSON)
    assert out == f"<{len(raw)} bytes>"
    assert "MARKO" not in out


def test_empty_body_is_empty_text():
    assert LogRedactor().body(b"", url=f"{API}/x", content_type=JSON) == ""
    assert LogRedactor().body(None, url=f"{API}/x", content_type=JSON) == ""


# ── Size cap ──────────────────────────────────────────────────────────────────

def test_body_cap_keeps_4096_bytes_and_states_total():
    payload = {"blob": "a" * 10000}
    raw = json.dumps(payload).encode()
    out = LogRedactor().body(raw, url=f"{API}/x", content_type=JSON)
    head, marker = out.split("...(truncated, ")
    assert marker == f"{len(raw)} bytes)"
    assert len(head.encode("utf-8")) == BODY_LIMIT


def test_body_cap_does_not_split_utf8():
    raw = ("a=" + "é" * 3000).encode("utf-8")
    out = LogRedactor().body(raw, url=f"{API}/x", content_type=FORM)
    assert out.endswith(f"...(truncated, {len(raw)} bytes)")
    out.split("...(truncated")[0].encode("utf-8")  # must be valid UTF-8


def test_body_at_limit_not_truncated():
    raw = json.dumps({"v": "x" * 100}).encode()
    assert len(raw) < BODY_LIMIT
    assert "truncated" not in LogRedactor().body(raw, url=f"{API}/x", content_type=JSON)


# ── Extra keys ────────────────────────────────────────────────────────────────

def test_extra_keys_added_to_builtin_list():
    red = LogRedactor(["xMarkerKey", " spaced_key "])
    out = json.loads(red.body(
        b'{"x_marker_key": "M1", "XMARKERKEY": "M2", "spaced-key": "M3", "password": "M4", "keep": 1}',
        url=f"{API}/x", content_type=JSON,
    ))
    assert out == {"x_marker_key": "***", "XMARKERKEY": "***", "spaced-key": "***", "password": "***", "keep": 1}


def test_builtin_keys_cannot_be_removed():
    assert "***" in LogRedactor([]).body(b'{"password": "p"}', url=f"{API}/x", content_type=JSON)


# ── WebSocket payloads ────────────────────────────────────────────────────────

def test_payload_json_redacted_and_capped():
    red = LogRedactor()
    assert json.loads(red.payload('{"type": "x", "token": "T"}')) == {"type": "x", "token": "***"}
    raw = '{"blob": "' + "b" * 9000 + '"}'
    big = red.payload(raw)
    assert big.endswith(f"...(truncated, {len(raw)} bytes)")


def test_payload_non_json_unparsed():
    text = "type: partyInfoResponse\nid: 1\ninvitationToken: MARKIT"
    out = LogRedactor().payload(text)
    assert out == f"<{len(text)} bytes, unparsed>"
    assert "MARKIT" not in out
