# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import json
from datetime import datetime, timezone

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.token_data import TokenData


class _CannedHttpClient(HttpClient):
    """Answers every request with one canned 200 JSON body."""

    def __init__(self, body) -> None:
        self._body = json.dumps(body).encode()

    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        return Result.success(HttpResponse(
            status_code=200,
            headers={"content-type": ["application/json"]},
            body=self._body,
        ))

    async def aclose(self) -> None:
        pass


@pytest.fixture
def fake_sdk():
    sdks = []

    async def make(body) -> AccelByteSDK:
        sdk = AccelByteSDK(
            base_url="https://example.test",
            client_id="client",
            client_secret="",
            namespace="ns",
            http_client=_CannedHttpClient(body),
        )
        await sdk.credentials.store_token(TokenData(
            access_token="token",
            expires_in=3600,
            issued_at=datetime.now(timezone.utc),
        ))
        sdks.append(sdk)
        return sdk

    yield make
