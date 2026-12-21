# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelvalidationdetail_model import ModelValidationDetail


@dataclass(kw_only=True)
class ModelInputValidationData:
    """Input validation rules for a specific field, including length limits, allowed characters, and regex settings."""

    field: str
    """Field name this validation applies to."""
    validation: ModelValidationDetail

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInputValidationData":
        return cls(
            field=d.get("field"),
            validation=ModelValidationDetail.from_dict(d["validation"])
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
