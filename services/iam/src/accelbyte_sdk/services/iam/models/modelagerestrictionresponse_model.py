# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelAgeRestrictionResponse:
    """Current age restriction configuration for the namespace."""

    age_restriction: int
    """Required registration age."""
    enable: bool
    """Whether age restriction is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelAgeRestrictionResponse":
        return cls(
            age_restriction=d.get("ageRestriction"),
            enable=d.get("enable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.age_restriction is not None:
            out["ageRestriction"] = self.age_restriction
        if self.enable is not None:
            out["enable"] = self.enable
        return out
