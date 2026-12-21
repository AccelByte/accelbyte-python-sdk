# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiartifactsamplingrule_model import APIArtifactSamplingRule


@dataclass(kw_only=True)
class APIArtifactTypeSamplingRules:
    """Sampling rules grouped by artifact outcome type."""

    crashed: APIArtifactSamplingRule
    success: APIArtifactSamplingRule
    unclaimed: APIArtifactSamplingRule | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIArtifactTypeSamplingRules":
        return cls(
            crashed=APIArtifactSamplingRule.from_dict(d["crashed"])
            if d.get("crashed")
            else None,
            success=APIArtifactSamplingRule.from_dict(d["success"])
            if d.get("success")
            else None,
            unclaimed=APIArtifactSamplingRule.from_dict(d["unclaimed"])
            if d.get("unclaimed")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.crashed is not None:
            out["crashed"] = self.crashed.to_dict()
        if self.success is not None:
            out["success"] = self.success.to_dict()
        if self.unclaimed is not None:
            out["unclaimed"] = self.unclaimed.to_dict()
        return out
