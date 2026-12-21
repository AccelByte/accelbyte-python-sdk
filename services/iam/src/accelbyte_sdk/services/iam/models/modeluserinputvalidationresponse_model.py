# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserInputValidationResponse:
    """Result of a user input field validation check."""

    message: str | None = None
    """Validation error message, if the input is invalid."""
    valid: bool
    """Whether the input passes all validation rules."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserInputValidationResponse":
        return cls(
            message=d.get("message"),
            valid=d.get("valid"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message is not None:
            out["message"] = self.message
        if self.valid is not None:
            out["valid"] = self.valid
        return out
