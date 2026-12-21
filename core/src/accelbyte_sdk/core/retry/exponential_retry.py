# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import random
from accelbyte_sdk.core.interfaces.http_retry import HttpRetry
from accelbyte_sdk.core.retry._classification import is_retriable
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.sdk_options import RetryOptions


class ExponentialRetry(HttpRetry):
    def __init__(
        self,
        max_attempts: int = 3,
        base_delay: float = 1.0,
        cap: float = 30.0,
        multiplier: float = 2.0,
        jitter: float = 0.25,
    ) -> None:
        self._max_attempts = max_attempts
        self._base_delay = base_delay
        self._cap = cap
        self._multiplier = multiplier
        self._jitter = jitter

    @classmethod
    def from_options(cls, options: RetryOptions) -> "ExponentialRetry":
        """Policy built from the Settings-Spec ``http_retry_*`` settings."""
        return cls(
            max_attempts=options.max,
            base_delay=options.base_delay,
            cap=options.max_delay,
            jitter=options.jitter,
        )

    def should_retry(
        self,
        request: HttpRequest,
        attempt: int,
        response: HttpResponse | None,
        error: Exception | None,
    ) -> tuple[bool, float]:
        # attempt is 1-based: 1 is the first failure. max_attempts retries follow the first try.
        if attempt > self._max_attempts:
            return False, 0.0
        if is_retriable(request, response, error):
            return True, self._delay(attempt)
        return False, 0.0

    def _delay(self, attempt: int) -> float:
        # Jitter first, then cap: the delay never exceeds the cap.
        delay = self._base_delay * (self._multiplier ** (attempt - 1))
        if self._jitter != 0.0:
            delay *= random.uniform(1 - self._jitter, 1 + self._jitter)
        return min(self._cap, delay)
