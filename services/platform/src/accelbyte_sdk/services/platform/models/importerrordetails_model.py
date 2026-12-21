# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ImportErrorDetails:
    """Error detail from a store import operation, including the error code, message, and substitution variables."""

    error_code: int | None = None
    """Numeric error code identifying the import failure reason."""
    error_field: str | None = None
    """Error field, exists if constraint violated exception"""
    error_message: str | None = None
    """Human-readable message describing the import failure."""
    error_value: str | None = None
    """Error value, exists if constraint violated exception"""
    message_variables: dict[str, str] | None = None
    """Key-value pairs used to substitute placeholders in the error message template."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportErrorDetails":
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
