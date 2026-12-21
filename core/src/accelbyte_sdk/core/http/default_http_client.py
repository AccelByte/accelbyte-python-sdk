# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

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

    async def __aenter__(self) -> "DefaultHttpClient":
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        await self.aclose()

    def _get_client(self) -> httpx.AsyncClient:
        # Created lazily so the pool binds to the event loop that uses it,
        # then reused so connections and TLS sessions are kept alive.
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(timeout=self._timeout)
        return self._client

    async def aclose(self) -> None:
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        try:
            resp = await self._get_client().request(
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
