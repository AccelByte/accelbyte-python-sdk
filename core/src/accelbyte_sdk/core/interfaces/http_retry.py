# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse


class HttpRetry(Protocol):
    @abstractmethod
    def should_retry(
        self,
        request: HttpRequest,
        attempt: int,
        response: HttpResponse | None,
        error: Exception | None,
    ) -> tuple[bool, float]:
        ...
