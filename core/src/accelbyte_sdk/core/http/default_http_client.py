# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import contextlib

import httpx
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.error_context import RequestInfo
from accelbyte_sdk.core.errors import error_context_from_exception


class DefaultHttpClient(HttpClient):
    def __init__(self, timeout: float = 60.0, connect_timeout: float = 10.0) -> None:
        self._timeout = httpx.Timeout(timeout=timeout, connect=connect_timeout)
        self._connect_timeout = connect_timeout
        self._client: httpx.AsyncClient | None = None
        self._building: asyncio.Task[httpx.AsyncClient] | None = None

    async def __aenter__(self) -> "DefaultHttpClient":
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        await self.aclose()

    async def _get_client(self) -> httpx.AsyncClient:
        # Created lazily so the pool binds to the event loop that uses it,
        # then reused so connections and TLS sessions are kept alive.
        if self._client is not None and not self._client.is_closed:
            return self._client
        # One build shared by all concurrent callers; a cancelled caller does not cancel it.
        if self._building is None or self._building.done():
            self._building = asyncio.create_task(self._build_client())
        return await asyncio.shield(self._building)

    async def _build_client(self) -> httpx.AsyncClient:
        # Building a client loads the TLS trust store, which would stall the loop.
        self._client = await asyncio.to_thread(httpx.AsyncClient, timeout=self._timeout)
        return self._client

    async def aclose(self) -> None:
        building = self._building
        if building is not None and not building.done():
            # Let the build finish so the client it creates gets closed too.
            with contextlib.suppress(Exception):
                await asyncio.shield(building)
        client, self._client = self._client, None
        if client is not None:
            await client.aclose()

    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        try:
            resp = await (await self._get_client()).request(
                method=request.method,
                url=request.url,
                headers=request.headers,
                content=request.body,
                timeout=(
                    httpx.Timeout(timeout=request.timeout, connect=self._connect_timeout)
                    if request.timeout is not None else httpx.USE_CLIENT_DEFAULT
                ),
            )
            headers: dict[str, list[str]] = {}
            for k, v in resp.headers.multi_items():
                headers.setdefault(k, []).append(v)
            return Result.success(HttpResponse(
                status_code=resp.status_code,
                headers=headers,
                body=resp.content,
            ))
        except Exception as e:
            return Result.failure(error_context_from_exception(
                RequestInfo(method=request.method, url=request.url), e,
            ))
