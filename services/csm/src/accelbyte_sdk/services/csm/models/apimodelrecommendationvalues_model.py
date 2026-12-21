# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelRecommendationValues:
    memory_limit_mi_b: int
    """Recommended memory limit, in MiB (always equal to the recommended memory request)."""
    request_cpu_millicores: int
    """Recommended CPU request, in millicores."""
    request_memory_mi_b: int
    """Recommended memory request, in MiB."""
    target_hpacpu_utilization_percent: int
    """Target HPA CPU utilization percent the CPU recommendation was computed against."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelRecommendationValues":
        return cls(
            memory_limit_mi_b=d.get("memoryLimitMiB"),
            request_cpu_millicores=d.get("requestCPUMillicores"),
            request_memory_mi_b=d.get("requestMemoryMiB"),
            target_hpacpu_utilization_percent=d.get("targetHPACPUUtilizationPercent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.memory_limit_mi_b is not None:
            out["memoryLimitMiB"] = self.memory_limit_mi_b
        if self.request_cpu_millicores is not None:
            out["requestCPUMillicores"] = self.request_cpu_millicores
        if self.request_memory_mi_b is not None:
            out["requestMemoryMiB"] = self.request_memory_mi_b
        if self.target_hpacpu_utilization_percent is not None:
            out[
                "targetHPACPUUtilizationPercent"
            ] = self.target_hpacpu_utilization_percent
        return out
