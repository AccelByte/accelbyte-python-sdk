# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelRecommendationUsage:
    cpu_usage_millicores: float
    """Windowed average observed CPU usage, in millicores."""
    deployed_hpacpu_target_percent: int | None = None
    """HPA target CPU utilization percent as reported live by the metrics backend, when available."""
    memory_usage_mi_b: float
    """Observed working-set memory usage, in MiB."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelRecommendationUsage":
        return cls(
            cpu_usage_millicores=d.get("cpuUsageMillicores"),
            deployed_hpacpu_target_percent=d.get("deployedHPACPUTargetPercent"),
            memory_usage_mi_b=d.get("memoryUsageMiB"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cpu_usage_millicores is not None:
            out["cpuUsageMillicores"] = self.cpu_usage_millicores
        if self.deployed_hpacpu_target_percent is not None:
            out["deployedHPACPUTargetPercent"] = self.deployed_hpacpu_target_percent
        if self.memory_usage_mi_b is not None:
            out["memoryUsageMiB"] = self.memory_usage_mi_b
        return out
