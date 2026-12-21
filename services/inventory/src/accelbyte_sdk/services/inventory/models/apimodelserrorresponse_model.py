# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsErrorResponse:
    """Standard error response returned when an inventory request fails."""

    error_code: int
    """Application-specific numeric error code."""
    error_message: str
    """Human-readable error message describing the failure."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsErrorResponse":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        return out
