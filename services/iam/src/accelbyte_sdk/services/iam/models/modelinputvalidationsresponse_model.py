# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelinputvalidationdata_model import ModelInputValidationData


@dataclass(kw_only=True)
class ModelInputValidationsResponse:
    """Input validation rules and version."""

    data: list[ModelInputValidationData]
    """List of input validation configurations."""
    from_default: bool
    version: int
    """Validation rule set version."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelInputValidationsResponse":
        return cls(
            data=[ModelInputValidationData.from_dict(x) for x in d.get("data") or []],
            from_default=d.get("fromDefault"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.from_default is not None:
            out["fromDefault"] = self.from_default
        if self.version is not None:
            out["version"] = self.version
        return out
