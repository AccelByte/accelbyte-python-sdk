# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.interfaces.http_retry import HttpRetry
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse


class NoRetry(HttpRetry):
    def should_retry(
        self,
        request: HttpRequest,
        attempt: int,
        response: HttpResponse | None,
        error: Exception | None,
    ) -> tuple[bool, float]:
        return False, 0.0
