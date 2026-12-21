# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ResponseErrorResponse:
    """Standard error response returned when a request fails."""

    error: str
    """Short error code or type."""
    error_code: int
    """Numeric AccelByte error code."""
    error_message: str
    """Human-readable description of the error."""
    errors: str
    """Additional error details or nested error information."""
    message_variables: dict[str, str]
    """Key-value pairs used to interpolate dynamic values into the error message."""
    name: str
    """Name of the error."""
    reason: str
    """Short phrase describing the reason for the error."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ResponseErrorResponse":
        return cls(
            error=d.get("error"),
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            errors=d.get("errors"),
            message_variables=d.get("messageVariables"),
            name=d.get("name"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error is not None:
            out["error"] = self.error
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.errors is not None:
            out["errors"] = self.errors
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables
        if self.name is not None:
            out["name"] = self.name
        if self.reason is not None:
            out["reason"] = self.reason
        return out
