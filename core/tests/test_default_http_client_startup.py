# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import time

import httpx
import pytest
from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient
from accelbyte_sdk.core.types.http_request import HttpRequest

_RealAsyncClient = httpx.AsyncClient


def _ok(request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, content=b"ok")


def _request() -> HttpRequest:
    return HttpRequest(method="GET", url="https://example.com/ping")


@pytest.fixture
def built_clients(monkeypatch):
    # Stands in for the TLS-trust-store load that makes client construction slow.
    built: list[httpx.AsyncClient] = []

    class SlowAsyncClient(_RealAsyncClient):
        def __init__(self, *args, **kwargs):
            time.sleep(0.5)
            kwargs.setdefault("transport", httpx.MockTransport(_ok))
            super().__init__(*args, **kwargs)
            built.append(self)

    monkeypatch.setattr(
        "accelbyte_sdk.core.http.default_http_client.httpx.AsyncClient",
        SlowAsyncClient,
    )
    return built


async def test_first_send_does_not_block_event_loop(built_clients):
    client = DefaultHttpClient()
    ticks = 0
    stop = asyncio.Event()

    async def heartbeat():
        nonlocal ticks
        while not stop.is_set():
            await asyncio.sleep(0.02)
            ticks += 1

    hb = asyncio.create_task(heartbeat())
    try:
        result = await client.send(_request())
    finally:
        stop.set()
        await hb

    assert result.is_ok()
    assert ticks >= 10, f"event loop stalled during first send (ticks={ticks})"
    await client.aclose()


async def test_concurrent_first_sends_build_one_client(built_clients):
    client = DefaultHttpClient()
    results = await asyncio.gather(*(client.send(_request()) for _ in range(5)))

    assert len(built_clients) == 1
    assert all(r.is_ok() for r in results)
    assert all(r.ok.status_code == 200 for r in results)
    await client.aclose()


async def test_aclose_during_first_send_closes_the_built_client(built_clients):
    client = DefaultHttpClient()
    send_task = asyncio.create_task(client.send(_request()))
    await asyncio.sleep(0.1)  # the client is still being built
    await client.aclose()
    await send_task

    assert len(built_clients) == 1
    assert built_clients[0].is_closed


async def test_concurrent_first_sends_call_to_thread_once(monkeypatch, built_clients):
    real_to_thread = asyncio.to_thread
    calls = 0

    async def counting_to_thread(func, /, *args, **kwargs):
        nonlocal calls
        calls += 1
        return await real_to_thread(func, *args, **kwargs)

    monkeypatch.setattr(asyncio, "to_thread", counting_to_thread)

    client = DefaultHttpClient()
    results = await asyncio.gather(*(client.send(_request()) for _ in range(5)))

    assert calls == 1
    assert all(r.is_ok() for r in results)
    await client.aclose()


async def test_failed_build_fails_that_send_and_next_send_retries(monkeypatch):
    attempts = 0

    def flaky_async_client(*args, **kwargs):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise RuntimeError("trust store load failed")
        kwargs.setdefault("transport", httpx.MockTransport(_ok))
        return _RealAsyncClient(*args, **kwargs)

    monkeypatch.setattr(
        "accelbyte_sdk.core.http.default_http_client.httpx.AsyncClient",
        flaky_async_client,
    )

    client = DefaultHttpClient()
    first = await client.send(_request())
    second = await client.send(_request())

    assert first.is_ok() is False
    assert second.is_ok()
    assert second.ok.status_code == 200
    assert attempts == 2
    await client.aclose()
