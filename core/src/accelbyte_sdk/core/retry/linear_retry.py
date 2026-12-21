# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.interfaces.http_retry import HttpRetry
from accelbyte_sdk.core.retry._classification import is_retriable
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse


class LinearRetry(HttpRetry):
    def __init__(self, max_attempts: int = 3, delay: float = 1.0) -> None:
        self._max_attempts = max_attempts
        self._delay = delay

    def should_retry(
        self,
        request: HttpRequest,
        attempt: int,
        response: HttpResponse | None,
        error: Exception | None,
    ) -> tuple[bool, float]:
        # attempt is 1-based: 1 is the first failure.
        if attempt > self._max_attempts:
            return False, 0.0
        if is_retriable(request, response, error):
            return True, self._delay
        return False, 0.0
