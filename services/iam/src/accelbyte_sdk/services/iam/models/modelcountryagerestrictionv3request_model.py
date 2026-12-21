# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCountryAgeRestrictionV3Request:
    """Request to update the age restriction for a country."""

    age_restriction: int
    """Required registration age."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCountryAgeRestrictionV3Request":
        return cls(
            age_restriction=d.get("ageRestriction"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.age_restriction is not None:
            out["ageRestriction"] = self.age_restriction
        return out
