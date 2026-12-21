# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelrecommendationfootprint_model import ApimodelRecommendationFootprint


@dataclass(kw_only=True)
class ApimodelRecommendationImpact:
    current: ApimodelRecommendationFootprint
    """Estimated footprint/cost of the app's current resource configuration."""
    estimated_monthly_savings_usd: float
    """Estimated monthly USD savings from adopting the recommendation (current cost minus recommended cost)."""
    recommended: ApimodelRecommendationFootprint
    """Estimated footprint/cost of the app's recommended resource configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelRecommendationImpact":
        return cls(
            current=ApimodelRecommendationFootprint.from_dict(d["current"])
            if d.get("current")
            else None,
            estimated_monthly_savings_usd=d.get("estimatedMonthlySavingsUsd"),
            recommended=ApimodelRecommendationFootprint.from_dict(d["recommended"])
            if d.get("recommended")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current is not None:
            out["current"] = self.current.to_dict()
        if self.estimated_monthly_savings_usd is not None:
            out["estimatedMonthlySavingsUsd"] = self.estimated_monthly_savings_usd
        if self.recommended is not None:
            out["recommended"] = self.recommended.to_dict()
        return out
