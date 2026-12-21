# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiartifactsamplingrule_model import APIArtifactSamplingRule


@dataclass(kw_only=True)
class APICoredumpSamplingRules:
    """Sampling rules for coredump artifact collection."""

    crashed: APIArtifactSamplingRule

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APICoredumpSamplingRules":
        return cls(
            crashed=APIArtifactSamplingRule.from_dict(d["crashed"])
            if d.get("crashed")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.crashed is not None:
            out["crashed"] = self.crashed.to_dict()
        return out
