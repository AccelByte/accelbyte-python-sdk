# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIArtifactSamplingRule:
    """Sampling rule that controls whether the system collects an artifact type and at what rate."""

    collect: bool
    """Whether the system should collect artifacts of this type."""
    percentage: int
    """Percentage of matching artifacts to collect."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIArtifactSamplingRule":
        return cls(
            collect=d.get("collect"),
            percentage=d.get("percentage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.collect is not None:
            out["collect"] = self.collect
        if self.percentage is not None:
            out["percentage"] = self.percentage
        return out
