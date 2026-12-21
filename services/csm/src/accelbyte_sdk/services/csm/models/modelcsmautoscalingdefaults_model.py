# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCSMAutoscalingDefaults:
    """Default CPU utilization thresholds used by the autoscaling policy."""

    cpu_utilization_default_percent: int
    """Default CPU utilization target percentage for autoscaling."""
    cpu_utilization_max_percent: int
    """Maximum CPU utilization percentage before scaling up."""
    cpu_utilization_min_percent: int
    """Minimum CPU utilization percentage before scaling down."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCSMAutoscalingDefaults":
        return cls(
            cpu_utilization_default_percent=d.get("cpuUtilizationDefaultPercent"),
            cpu_utilization_max_percent=d.get("cpuUtilizationMaxPercent"),
            cpu_utilization_min_percent=d.get("cpuUtilizationMinPercent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cpu_utilization_default_percent is not None:
            out["cpuUtilizationDefaultPercent"] = self.cpu_utilization_default_percent
        if self.cpu_utilization_max_percent is not None:
            out["cpuUtilizationMaxPercent"] = self.cpu_utilization_max_percent
        if self.cpu_utilization_min_percent is not None:
            out["cpuUtilizationMinPercent"] = self.cpu_utilization_min_percent
        return out
