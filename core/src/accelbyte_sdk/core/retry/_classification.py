# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio

from accelbyte_sdk.core.errors import kind_for_exception
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse

# Server state is unknown: the backend may have committed before failing.
# 4xx (including 429) is a caller error and is never retried.
_AMBIGUOUS_STATUSES = {500, 502, 503, 504}

# Transport failures worth retrying: the request never got a usable answer.
# Config errors (invalid URL, unsupported protocol), parse errors, unknown errors
# and cancellation are never retried.
_RETRIABLE_TRANSPORT_KINDS = {ErrorKind.TIMEOUT, ErrorKind.NETWORK_UNREACHABLE}

# Methods retried by default: GET, HEAD, OPTIONS only. AGS gives no idempotency
# guarantee for writes (a 5xx can follow a committed write), so PUT, DELETE, POST and
# PATCH are retried only when that request opts in (with_retry_non_idempotent). The retry loop
# (HttpRequestBuilder) enforces this gate for every policy, so classification here is method-agnostic.
SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})


def may_retry_method(request: HttpRequest) -> bool:
    return request.retry_non_idempotent or request.method.upper() in SAFE_METHODS


def is_retriable(
    request: HttpRequest,
    response: HttpResponse | None,
    error: Exception | None,
) -> bool:
    if isinstance(error, (asyncio.CancelledError, KeyboardInterrupt)):
        return False
    # Transport errors: only timeout / network-unreachable kinds.
    # Connection-phase failures included.
    if error is not None:
        if kind_for_exception(error) not in _RETRIABLE_TRANSPORT_KINDS:
            return False
        return True
    if response is None:
        return False
    if response.status_code in _AMBIGUOUS_STATUSES:
        return True
    return False
