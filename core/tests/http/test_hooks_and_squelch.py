# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

import pytest

from accelbyte_sdk.core.http.event_firing_http_client import LOG_SQUELCH_HEADER, EventFiringHttpClient
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result

pytestmark = pytest.mark.asyncio


class RecordingTransport(HttpClient):
    def __init__(self) -> None:
        self.seen: list[HttpRequest] = []

    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        self.seen.append(request)
        return Result.success(HttpResponse(status_code=200, headers={}, body=b""))

    async def aclose(self) -> None:
        return None


class RecordingDebugger:
    def __init__(self) -> None:
        self.traces: list[str] = []

    def level(self) -> LogLevel:
        return LogLevel.TRACE

    def trace(self, msg, *fields) -> None:
        self.traces.append(msg)

    def error(self, msg, *fields) -> None:
        self.traces.append(msg)


def _request(**headers: str) -> HttpRequest:
    return HttpRequest(method="GET", url="https://x.io/a", headers=dict(headers))


async def test_pre_and_post_send_hooks_run_in_order_and_may_replace():
    transport = RecordingTransport()
    client = EventFiringHttpClient(transport, RecordingDebugger())
    order: list[str] = []

    def pre1(req: HttpRequest):
        order.append("pre1")
        req.headers["X-Hook"] = "1"

    def faulty(req: HttpRequest):
        raise RuntimeError("faulty hook")

    def pre2(req: HttpRequest):
        order.append("pre2")
        return HttpRequest(method=req.method, url=req.url, headers={**req.headers, "X-Hook": req.headers["X-Hook"] + "2"})

    def post(req: HttpRequest, result: Result[HttpResponse]):
        order.append("post")
        return Result.success(HttpResponse(status_code=201, headers={}, body=b""))

    for hook in (pre1, faulty, pre2):
        client.add_pre_send_hook(hook)
    client.add_post_send_hook(post)

    result = await client.send(_request())

    assert transport.seen[0].headers["X-Hook"] == "12"
    assert result.ok.status_code == 201
    assert order == ["pre1", "pre2", "post"]


async def test_log_squelch_suppresses_logging_and_is_never_sent():
    transport = RecordingTransport()
    debugger = RecordingDebugger()
    client = EventFiringHttpClient(transport, debugger)

    await client.send(_request(**{"x-ab-logsquelch": "true"}))
    assert debugger.traces == []
    assert all(k.lower() != LOG_SQUELCH_HEADER.lower() for k in transport.seen[0].headers)

    await client.send(_request())
    assert debugger.traces  # a normal request logs

    debugger.traces.clear()
    await client.send(_request(**{LOG_SQUELCH_HEADER: "false"}))
    assert debugger.traces  # false keeps logging on
    assert all(k.lower() != LOG_SQUELCH_HEADER.lower() for k in transport.seen[2].headers)
