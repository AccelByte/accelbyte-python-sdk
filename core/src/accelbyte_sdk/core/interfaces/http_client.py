# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result


class HttpClient(Protocol):
    @abstractmethod
    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        ...

    async def aclose(self) -> None:
        """Release pooled connections. Default is a no-op for stateless clients."""
        return None
