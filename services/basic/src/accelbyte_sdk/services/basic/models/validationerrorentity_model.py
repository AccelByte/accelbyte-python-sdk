# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fieldvalidationerror_model import FieldValidationError


@dataclass(kw_only=True)
class ValidationErrorEntity:
    """Error response containing a numeric error code, a human-readable message, and field-level validation errors."""

    error_code: int
    """Numeric error code"""
    error_message: str
    """Human-readable description of the error."""
    errors: list[FieldValidationError] | None = None
    """List of field-level validation errors, each identifying the field and the reason it failed validation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ValidationErrorEntity":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            errors=[FieldValidationError.from_dict(x) for x in d.get("errors") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.errors is not None:
            out["errors"] = [x.to_dict() for x in self.errors]
        return out
