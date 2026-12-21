# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelvalidationdetailpublic_model import ModelValidationDetailPublic


@dataclass(kw_only=True)
class ModelInputValidationDataPublic:
    """Public input validation configuration for a specific field."""

    field: str
    """Field name this validation applies to."""
    validation: ModelValidationDetailPublic

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInputValidationDataPublic":
        return cls(
            field=d.get("field"),
            validation=ModelValidationDetailPublic.from_dict(d["validation"])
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
