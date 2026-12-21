# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .validation_model import Validation


@dataclass(kw_only=True)
class ModelInputValidationUpdatePayload:
    """Payload for updating input validation configuration."""

    field: str
    """Field name to update validation for."""
    validation: Validation
    """Input validation rules for a user field, including character restrictions and length limits."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInputValidationUpdatePayload":
        return cls(
            field=d.get("field"),
            validation=Validation.from_dict(d["validation"])
            if d.get("validation")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.field is not None:
            out["field"] = self.field
        if self.validation is not None:
            out["validation"] = self.validation.to_dict()
        return out
