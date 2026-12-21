# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiErrorResponseBody:
    """Standard error response containing an error code and message."""

    error_code: int
    """Numeric error code identifying the specific error condition."""
    error_message: str
    """Human-readable description of the error."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiErrorResponseBody":
        return cls(
            error_code=d.get("ErrorCode"),
            error_message=d.get("ErrorMessage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["ErrorCode"] = self.error_code
        if self.error_message is not None:
            out["ErrorMessage"] = self.error_message
        return out
