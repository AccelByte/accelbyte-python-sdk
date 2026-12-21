# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Body logging and redaction, end to end through AccelByteSDK's real request path.

The stub transport sits where the network would be; the recording debugger captures every
log call. Every marker value in the traffic must be absent from the captured log text.
"""

from __future__ import annotations

import json

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.types.enums import ErrorKind, LogLevel
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.log_field import LogField
from accelbyte_sdk.core.types.result import Result

pytestmark = pytest.mark.asyncio

API = "https://api.example.test"
EXTRA_KEY = "xMarkerKey"

# Every header, query parameter and body key the spec names, plus the consumer key.
BODY_KEYS = [
    "password", "newPassword", "clientSecret", "accessToken", "refreshToken", "idToken",
    "token", "code", "codeVerifier", "secret", "apiKey", "privateKey", "otp", "mfaCode",
    "email", "emailAddress", "phoneNumber", "dateOfBirth", "birthDate", "address",
    "userName", "displayName", "uniqueDisplayName", "ip", "ipAddress", "deviceId",
    "ticket", "loginQueueTicket", "linkingToken", "mfaToken",
]
QUERY_KEYS = [
    "access_token", "refresh_token", "id_token", "token", "code", "code_verifier",
    "client_secret", "password", "api_key", "signature",
]


def _marker(tag: str) -> str:
    return f"MARK{tag}X9Q"


class StubTransport(HttpClient):
    """Stands in for the network: records what was sent and answers with a marked response."""

    def __init__(self, response: HttpResponse) -> None:
        self.response = response
        self.seen: list[HttpRequest] = []

    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        self.seen.append(request)
        return Result.success(self.response)

    async def aclose(self) -> None:
        return None


class RecordingDebugger:
    """Records every call as (level, message, fields). Level is configurable."""

    def __init__(self, level: LogLevel = LogLevel.TRACE) -> None:
        self._level = level
        self.calls: list[tuple[str, str, list[LogField]]] = []

    def level(self) -> LogLevel:
        return self._level

    def set_level(self, level: LogLevel) -> None:
        self._level = level

    def _record(self, name: str, msg: str, fields: tuple[LogField, ...]) -> None:
        self.calls.append((name, msg, list(fields)))

    def trace(self, msg, *fields) -> None:
        self._record("trace", msg, fields)

    def debug(self, msg, *fields) -> None:
        self._record("debug", msg, fields)

    def info(self, msg, *fields) -> None:
        self._record("info", msg, fields)

    def warn(self, msg, *fields) -> None:
        self._record("warn", msg, fields)

    def error(self, msg, *fields) -> None:
        self._record("error", msg, fields)

    def text(self) -> str:
        """Everything a logger would print: messages and rendered fields."""
        parts = []
        for _, msg, fields in self.calls:
            parts.append(msg)
            parts.extend(f"{f.key}={f.value}" for f in fields)
        return "\n".join(parts)

    def field(self, key: str) -> str | None:
        for _, _, fields in self.calls:
            for f in fields:
                if f.key == key:
                    return str(f.value)
        return None


def _sdk(stub: StubTransport, debugger: RecordingDebugger, **options) -> AccelByteSDK:
    return AccelByteSDK(
        base_url=API,
        client_id="cid",
        client_secret="csec",
        namespace="ns",
        http_client=stub,
        debugger=debugger,
        **options,
    )


def _marked_json_body() -> dict:
    body: dict = {key: _marker(key) for key in BODY_KEYS}
    body[EXTRA_KEY] = _marker("extra")
    body["nested"] = {"deep": {key: _marker("n" + key) for key in BODY_KEYS[:3]}}
    body["items"] = [{"clientSecret": _marker("arr1")}, {"keep": "visible", "ip": _marker("arr2")}]
    return body


def _marked_url() -> str:
    query = "&".join(f"{k}={_marker('q' + k)}" for k in QUERY_KEYS)
    return f"{API}/v1/things?{query}#{_marker('fragment')}"


def _marked_headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {_marker('auth')}",
        "Proxy-Authorization": f"Basic {_marker('proxy')}",
        "Cookie": f"sid={_marker('cookie')}",
        "X-Api-Key": _marker("apikeyhdr"),
        "X-Auth-Token": _marker("authtokenhdr"),
    }


def _marked_response() -> HttpResponse:
    body = json.dumps(_marked_json_body()).encode("utf-8")
    return HttpResponse(
        status_code=200,
        headers={
            "Content-Type": ["application/json"],
            "Set-Cookie": [f"sid={_marker('setcookie')}; Path=/"],
            "Authorization": [f"Bearer {_marker('respauth')}"],
            "X-Trace": ["ok"],
        },
        body=body,
    )


def _markers() -> list[str]:
    names = (
        [f"auth", "proxy", "cookie", "apikeyhdr", "authtokenhdr", "fragment", "setcookie", "respauth", "extra"]
        + [f"q{k}" for k in QUERY_KEYS]
        + [f"n{k}" for k in BODY_KEYS[:3]]
        + BODY_KEYS
        + ["arr1", "arr2"]
    )
    return [_marker(n) for n in names]


async def test_conformance_no_marker_in_log_text_with_full_logging():
    """Spec conformance: every header, query, JSON and form key with body logging on, at Trace."""
    stub = StubTransport(_marked_response())
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True, log_redact_keys=[EXTRA_KEY])

    json_result = await (
        sdk.raw().post(_marked_url())
        .with_header("Authorization", f"Bearer {_marker('auth')}")
        .with_header("Proxy-Authorization", f"Basic {_marker('proxy')}")
        .with_header("Cookie", f"sid={_marker('cookie')}")
        .with_header("X-Api-Key", _marker("apikeyhdr"))
        .with_header("X-Auth-Token", _marker("authtokenhdr"))
        .with_json_body(_marked_json_body())
        .execute()
    )
    assert json_result.is_ok() and json_result.ok.status_code == 200

    form = {key: _marker(key) for key in BODY_KEYS}
    form[EXTRA_KEY] = _marker("extra")
    form_result = await (
        sdk.raw().post(f"{API}/v1/form")
        .with_form_data(form)
        .execute()
    )
    assert form_result.is_ok()

    # The wire still carries the real values: redaction only touches the log.
    assert _marker("password") in stub.seen[0].body.decode("utf-8")
    assert _marker("password") in stub.seen[1].body.decode("utf-8")

    text = debugger.text()
    assert "[HTTP REQ]" in text and "[HTTP RES]" in text
    for marker in _markers():
        assert marker not in text, f"marker leaked into log: {marker}"
    # The masking is visible, so the body really went through the redactor.
    assert '"clientSecret": "***"' in debugger.field("body")


async def test_request_path_logs_redacted_headers_and_url():
    stub = StubTransport(_marked_response())
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger)

    await sdk.raw().get(_marked_url()).with_header("Authorization", f"Bearer {_marker('auth')}").execute()

    req_line = next(msg for name, msg, _ in debugger.calls if msg.startswith("[HTTP REQ]"))
    assert "access_token=***" in req_line and "signature=***" in req_line
    assert "#" not in req_line
    req_fields = next(fields for _, msg, fields in debugger.calls if msg.startswith("[HTTP REQ]"))
    auth = [f.value for f in req_fields if f.key == "Authorization"]
    assert auth == ["Bearer ***"]


async def test_body_logging_off_logs_no_body_text():
    stub = StubTransport(_marked_response())
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger)  # http_enable_body_logging is off by default

    await sdk.raw().post(f"{API}/v1/x").with_json_body(_marked_json_body()).execute()

    assert debugger.field("body") is None
    assert debugger.field("headers") is None
    assert "[HTTP REQ]" in debugger.text()
    assert _marker("password") not in debugger.text()


async def test_body_logging_on_but_level_above_trace_logs_nothing():
    stub = StubTransport(_marked_response())
    debugger = RecordingDebugger(LogLevel.DEBUG)
    sdk = _sdk(stub, debugger, log_http_body=True)

    await sdk.raw().post(f"{API}/v1/x").with_json_body(_marked_json_body()).execute()

    assert [c for c in debugger.calls if c[1].startswith("[HTTP")] == []
    assert _marker("password") not in debugger.text()


async def test_non_json_content_type_logged_as_size_only():
    response = HttpResponse(status_code=200, headers={"Content-Type": ["image/png"]}, body=b"\x89PNG" + b"\x00" * 20)
    stub = StubTransport(response)
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True)

    result = await sdk.raw().get(f"{API}/v1/image").execute()
    assert result.is_ok()

    assert debugger.field("body") == "<24 bytes, image/png>"
    assert "PNG" not in debugger.text()


async def test_oauth_url_bodies_never_logged():
    body = json.dumps({"password": _marker("oauthpw")}).encode("utf-8")
    response = HttpResponse(status_code=200, headers={"Content-Type": ["application/json"]}, body=body)
    stub = StubTransport(response)
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True)

    request_body = json.dumps({"password": _marker("oauthreq")}).encode("utf-8")
    await sdk.raw().post(f"{API}/iam/v3/oauth/token").with_json_body({"password": _marker("oauthreq")}).execute()

    bodies = [f.value for _, _, fields in debugger.calls for f in fields if f.key == "body"]
    assert bodies == [f"<{len(request_body)} bytes>", f"<{len(body)} bytes>"]
    assert _marker("oauthpw") not in debugger.text()
    assert _marker("oauthreq") not in debugger.text()


async def test_logout_url_bodies_never_logged():
    stub = StubTransport(_marked_response())
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True)

    await sdk.raw().post(f"{API}/v1/public/logout").with_json_body({"token": _marker("logout")}).execute()

    assert debugger.field("body") is not None and debugger.field("body").startswith("<")
    assert _marker("logout") not in debugger.text()


async def test_body_cap_4096_through_request_path():
    big = {"blob": "z" * 9000}
    raw = json.dumps(big).encode("utf-8")
    response = HttpResponse(status_code=200, headers={"Content-Type": ["application/json"]}, body=raw)
    stub = StubTransport(response)
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True)

    await sdk.raw().get(f"{API}/v1/big").execute()

    logged = debugger.field("body")
    assert logged.endswith(f"...(truncated, {len(raw)} bytes)")
    head = logged[: logged.index("...(truncated")]
    assert len(head.encode("utf-8")) <= 4096


async def test_unparsable_body_logged_as_unparsed():
    raw = b'{"password": "' + _marker("broken").encode() + b'"'
    response = HttpResponse(status_code=200, headers={"Content-Type": ["application/json"]}, body=raw)
    stub = StubTransport(response)
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True)

    await sdk.raw().get(f"{API}/v1/broken").execute()

    assert debugger.field("body") == f"<{len(raw)} bytes, unparsed>"
    assert _marker("broken") not in debugger.text()


async def test_log_redact_keys_setting_masks_extra_key_in_responses():
    body = json.dumps({EXTRA_KEY: _marker("setting"), "keep": "yes"}).encode("utf-8")
    response = HttpResponse(status_code=200, headers={"Content-Type": ["application/json"]}, body=body)
    stub = StubTransport(response)
    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(stub, debugger, log_http_body=True, log_redact_keys=[EXTRA_KEY])

    await sdk.raw().get(f"{API}/v1/x").execute()

    assert _marker("setting") not in debugger.text()
    assert json.loads(debugger.field("body")) == {EXTRA_KEY: "***", "keep": "yes"}


async def test_error_message_embedding_url_is_redacted():
    class FailingTransport(StubTransport):
        async def send(self, request: HttpRequest) -> Result[HttpResponse]:
            msg = f"connect failed: {request.url}"
            return Result.failure(ErrorContext(ErrorKind.NETWORK_UNREACHABLE, msg))

    debugger = RecordingDebugger(LogLevel.TRACE)
    sdk = _sdk(FailingTransport(_marked_response()), debugger)

    # POST: a GET would be retried by the default policy and slow the test down.
    result = await sdk.raw().post(_marked_url()).execute()
    assert result.is_err()

    errors = [msg for name, msg, _ in debugger.calls if name == "error"]
    assert errors and all(_marker("qaccess_token") not in m for m in errors)
    assert "access_token=***" in errors[0]
