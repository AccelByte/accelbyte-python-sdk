# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FieldValidationError:
    """Validation error for a specific field, including the field name, submitted value, and error details."""

    error_code: str | None = None
    """Error code identifying the validation failure category."""
    error_field: str | None = None
    """Name of the field that failed validation."""
    error_message: str | None = None
    """Human-readable description of the validation error."""
    error_value: str | None = None
    """The value submitted for the field that failed validation."""
    message_variables: dict[str, str] | None = None
    """Key-value pairs substituted into the error message template."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FieldValidationError":
        return cls(
            error_code=d.get("errorCode"),
            error_field=d.get("errorField"),
            error_message=d.get("errorMessage"),
            error_value=d.get("errorValue"),
            message_variables=d.get("messageVariables"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_field is not None:
            out["errorField"] = self.error_field
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.error_value is not None:
            out["errorValue"] = self.error_value
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables
        return out
