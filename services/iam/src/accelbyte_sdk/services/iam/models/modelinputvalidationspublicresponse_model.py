# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelinputvalidationdatapublic_model import ModelInputValidationDataPublic


@dataclass(kw_only=True)
class ModelInputValidationsPublicResponse:
    """Public input validation rules and version."""

    data: list[ModelInputValidationDataPublic]
    """List of input validation configurations."""
    version: int
    """Validation rule set version."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInputValidationsPublicResponse":
        return cls(
            data=[
                ModelInputValidationDataPublic.from_dict(x) for x in d.get("data") or []
            ],
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.version is not None:
            out["version"] = self.version
        return out
