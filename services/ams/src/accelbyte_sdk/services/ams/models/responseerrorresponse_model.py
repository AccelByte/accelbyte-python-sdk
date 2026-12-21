# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ResponseErrorResponse:
    """Standard error response returned by the API."""

    error_message: str
    """Human-readable error message."""
    error_type: str
    """Category of error returned by the API."""
    trace_id: str
    """Trace identifier clients can use to correlate logs for the error."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ResponseErrorResponse":
        return cls(
            error_message=d.get("errorMessage"),
            error_type=d.get("errorType"),
            trace_id=d.get("traceId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.error_type is not None:
            out["errorType"] = self.error_type
        if self.trace_id is not None:
            out["traceId"] = self.trace_id
        return out
