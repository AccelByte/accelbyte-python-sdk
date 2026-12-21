# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
import httpx
from unittest.mock import AsyncMock, MagicMock, patch
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.log_field import LogField
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient
from accelbyte_sdk.core.http.event_firing_http_client import EventFiringHttpClient
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.types.result import Result


async def test_default_http_client_success(respx_mock):
    respx_mock.get("https://example.com/ping").mock(return_value=httpx.Response(200, content=b"pong"))
    client = DefaultHttpClient()
    req = HttpRequest(method="GET", url="https://example.com/ping")
    result = await client.send(req)
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert result.ok.body == b"pong"


async def test_default_http_client_transport_error():
    client = DefaultHttpClient()
    req = HttpRequest(method="GET", url="https://0.0.0.0:1/unreachable")
    result = await client.send(req)
    assert result.is_err()


async def test_default_http_client_reuses_one_connection_pool(respx_mock):
    respx_mock.get("https://example.com/ping").mock(return_value=httpx.Response(200))
    with patch(
        "accelbyte_sdk.core.http.default_http_client.httpx.AsyncClient",
        wraps=httpx.AsyncClient,
    ) as ctor:
        client = DefaultHttpClient()
        req = HttpRequest(method="GET", url="https://example.com/ping")
        await client.send(req)
        await client.send(req)
        await client.send(req)
        assert ctor.call_count == 1
        await client.aclose()


async def test_default_http_client_aclose_closes_pool(respx_mock):
    respx_mock.get("https://example.com/ping").mock(return_value=httpx.Response(200))
    client = DefaultHttpClient()
    await client.send(HttpRequest(method="GET", url="https://example.com/ping"))
    pool = client._client
    await client.aclose()
    assert pool.is_closed


async def test_default_http_client_aclose_before_send_is_noop():
    await DefaultHttpClient().aclose()


async def test_default_http_client_async_context_manager(respx_mock):
    respx_mock.get("https://example.com/ping").mock(return_value=httpx.Response(200))
    async with DefaultHttpClient() as client:
        await client.send(HttpRequest(method="GET", url="https://example.com/ping"))
        pool = client._client
    assert pool.is_closed


async def test_event_firing_aclose_forwards_to_inner():
    inner = MagicMock()
    inner.aclose = AsyncMock()
    await EventFiringHttpClient(inner, NoOpDebugger()).aclose()
    inner.aclose.assert_awaited_once()


async def test_event_firing_logs_trace(capsys, respx_mock):
    respx_mock.get("https://example.com/").mock(return_value=httpx.Response(200, content=b"ok"))
    from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
    debugger = ConsoleDebugger(level=LogLevel.TRACE)
    inner = DefaultHttpClient()
    client = EventFiringHttpClient(inner, debugger)
    req = HttpRequest(method="GET", url="https://example.com/")
    await client.send(req)
    out = capsys.readouterr().out
    assert "[HTTP REQ]" in out
    assert "[HTTP RES]" in out


async def test_event_firing_redacts_auth(capsys, respx_mock):
    respx_mock.get("https://example.com/").mock(return_value=httpx.Response(200, content=b"ok"))
    from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
    debugger = ConsoleDebugger(level=LogLevel.TRACE)
    inner = DefaultHttpClient()
    client = EventFiringHttpClient(inner, debugger)
    req = HttpRequest(method="GET", url="https://example.com/", headers={"Authorization": "Bearer secret123"})
    await client.send(req)
    out = capsys.readouterr().out
    assert "secret123" not in out
    assert "Bearer ***" in out
