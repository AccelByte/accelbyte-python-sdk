# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ResponseError:
    """Generic error response returned by challenge service operations."""

    attributes: dict[str, str]
    """Key-value attributes providing context about the error."""
    error_code: int
    """Numeric error code identifying the error."""
    error_message: str
    """Human-readable message describing the error."""
    message: str
    """Detailed error message providing further context."""
    name: str
    """Short name or code for the error type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ResponseError":
        return cls(
            attributes=d.get("attributes"),
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            message=d.get("message"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.message is not None:
            out["message"] = self.message
        if self.name is not None:
            out["name"] = self.name
        return out
