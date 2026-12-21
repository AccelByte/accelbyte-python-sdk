# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelRecommendationCurrentState:
    cpu_limit: int | None = None
    """Currently configured CPU limit in millicores."""
    memory_limit: int | None = None
    """Currently configured memory limit in MiB."""
    replicas: int | None = None
    """Currently running replica count."""
    request_cpu: int
    """Currently requested CPU allocation in millicores."""
    request_memory: int
    """Currently requested memory allocation in MiB."""
    target_hpacpu_utilization_percent: int | None = None
    """Currently deployed HPA target CPU utilization percent."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelRecommendationCurrentState":
        return cls(
            cpu_limit=d.get("cpuLimit"),
            memory_limit=d.get("memoryLimit"),
            replicas=d.get("replicas"),
            request_cpu=d.get("requestCPU"),
            request_memory=d.get("requestMemory"),
            target_hpacpu_utilization_percent=d.get("targetHPACPUUtilizationPercent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cpu_limit is not None:
            out["cpuLimit"] = self.cpu_limit
        if self.memory_limit is not None:
            out["memoryLimit"] = self.memory_limit
        if self.replicas is not None:
            out["replicas"] = self.replicas
        if self.request_cpu is not None:
            out["requestCPU"] = self.request_cpu
        if self.request_memory is not None:
            out["requestMemory"] = self.request_memory
        if self.target_hpacpu_utilization_percent is not None:
            out[
                "targetHPACPUUtilizationPercent"
            ] = self.target_hpacpu_utilization_percent
        return out
