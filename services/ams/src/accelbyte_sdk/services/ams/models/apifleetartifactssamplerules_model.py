# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apicoredumpsamplingrules_model import APICoredumpSamplingRules
from .apiartifacttypesamplingrules_model import APIArtifactTypeSamplingRules


@dataclass(kw_only=True)
class APIFleetArtifactsSampleRules:
    """Artifact sampling rules applied to a fleet."""

    coredumps: APICoredumpSamplingRules
    logs: APIArtifactTypeSamplingRules

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetArtifactsSampleRules":
        return cls(
            coredumps=APICoredumpSamplingRules.from_dict(d["coredumps"])
            if d.get("coredumps")
            else None,
            logs=APIArtifactTypeSamplingRules.from_dict(d["logs"])
            if d.get("logs")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.coredumps is not None:
            out["coredumps"] = self.coredumps.to_dict()
        if self.logs is not None:
            out["logs"] = self.logs.to_dict()
        return out
