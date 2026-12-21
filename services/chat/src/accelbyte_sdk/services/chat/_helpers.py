# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import json
import time
from datetime import timedelta
from typing import Any, Callable, TypeVar

from accelbyte_sdk.core.errors import error_context_from_response
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.http.http_request_builder import HttpRequestBuilder
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result


def to_json(value: Any) -> Any:
    """Convert models (and lists or dicts of them) into JSON-ready values."""
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if isinstance(value, (list, tuple)):
        return [to_json(item) for item in value]
    if isinstance(value, dict):
        return {key: to_json(item) for key, item in value.items()}
    return value


def decode(response: HttpResponse) -> Any:
    return json.loads(response.body) if response.body else None


T = TypeVar("T")


def parse(response: HttpResponse, build: Callable[[Any], T]) -> Result[T]:
    """Decode a success body and build the result; a malformed body is a PARSE_ERROR failure."""
    try:
        return Result.success(build(decode(response)))
    except (ValueError, TypeError, KeyError, AttributeError) as error:
        return Result.failure(
            ErrorContext(
                ErrorKind.PARSE_ERROR, str(error) or type(error).__name__, cause=error
            )
        )


async def send(builder: HttpRequestBuilder) -> Result[HttpResponse]:
    """Send the request and turn HTTP error statuses into a failed Result."""
    started = time.monotonic()
    result = await builder.execute()
    if result.is_err():
        return result
    response = result.ok
    if response.status_code >= 400:
        return Result.failure(
            error_context_from_response(
                builder.request_info(),
                response,
                timedelta(seconds=time.monotonic() - started),
            )
        )
    return result
