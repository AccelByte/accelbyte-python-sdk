# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RequestHistory:
    """Record of an HTTP request made during an operation, including timing and response."""

    request_time: str | None = None
    """Timestamp of the outgoing request. Format: ISO 8601 (RFC 3339)."""
    response_body: dict[str, Any] | None = None
    """Response body returned for this request."""
    response_time: str | None = None
    """Timestamp when the response arrived. Format: ISO 8601 (RFC 3339)."""
    status: str | None = None
    """Outcome status of the request."""
    status_code: int | None = None
    """HTTP status code returned by the request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RequestHistory":
        return cls(
            request_time=d.get("requestTime"),
            response_body=d.get("responseBody"),
            response_time=d.get("responseTime"),
            status=d.get("status"),
            status_code=d.get("statusCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.request_time is not None:
            out["requestTime"] = self.request_time
        if self.response_body is not None:
            out["responseBody"] = self.response_body
        if self.response_time is not None:
            out["responseTime"] = self.response_time
        if self.status is not None:
            out["status"] = self.status
        if self.status_code is not None:
            out["statusCode"] = self.status_code
        return out
