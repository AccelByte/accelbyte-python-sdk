# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelrecommendationcurrentstate_model import ApimodelRecommendationCurrentState
from .apimodelrecommendationimpact_model import ApimodelRecommendationImpact
from .apimodelrecommendationvalues_model import ApimodelRecommendationValues
from .apimodelrecommendationusage_model import ApimodelRecommendationUsage


@dataclass(kw_only=True)
class ApimodelAppResourceRecommendationV5Response:
    confidence: str
    """Confidence tier of the recommendation."""
    current: ApimodelRecommendationCurrentState
    """The app's current, deployed resource configuration."""
    impact: ApimodelRecommendationImpact
    """Single-app cost/footprint impact of adopting the recommendation."""
    reasoning: list[str]
    """Human-readable explanation of how the recommendation was derived."""
    recommendation: ApimodelRecommendationValues
    """The recommended CPU/memory sizing."""
    usage: ApimodelRecommendationUsage
    """Observed CPU/memory usage this recommendation is based on."""
    warnings: list[str]
    """Human-readable warnings about data quality or clamped values, if any."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelAppResourceRecommendationV5Response":
        return cls(
            confidence=d.get("confidence"),
            current=ApimodelRecommendationCurrentState.from_dict(d["current"])
            if d.get("current")
            else None,
            impact=ApimodelRecommendationImpact.from_dict(d["impact"])
            if d.get("impact")
            else None,
            reasoning=d.get("reasoning", []),
            recommendation=ApimodelRecommendationValues.from_dict(d["recommendation"])
            if d.get("recommendation")
            else None,
            usage=ApimodelRecommendationUsage.from_dict(d["usage"])
            if d.get("usage")
            else None,
            warnings=d.get("warnings", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.confidence is not None:
            out["confidence"] = self.confidence
        if self.current is not None:
            out["current"] = self.current.to_dict()
        if self.impact is not None:
            out["impact"] = self.impact.to_dict()
        if self.reasoning is not None:
            out["reasoning"] = self.reasoning
        if self.recommendation is not None:
            out["recommendation"] = self.recommendation.to_dict()
        if self.usage is not None:
            out["usage"] = self.usage.to_dict()
        if self.warnings is not None:
            out["warnings"] = self.warnings
        return out
