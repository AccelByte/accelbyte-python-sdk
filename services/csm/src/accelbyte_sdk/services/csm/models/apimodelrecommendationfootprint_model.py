# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelRecommendationFootprint:
    estimated_monthly_cost_usd: float
    """Estimated monthly USD cost."""
    estimated_node_count: int
    """Estimated number of nodes needed (max of CPU-bound and memory-bound)."""
    per_replica_cpu_millicores: int
    """Per-replica CPU footprint including sidecar overhead, in millicores."""
    per_replica_memory_mi_b: int
    """Per-replica memory footprint including sidecar overhead, in MiB."""
    replicas: int
    """Replica count used for this estimate (unchanged between current and recommended)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelRecommendationFootprint":
        return cls(
            estimated_monthly_cost_usd=d.get("estimatedMonthlyCostUsd"),
            estimated_node_count=d.get("estimatedNodeCount"),
            per_replica_cpu_millicores=d.get("perReplicaCPUMillicores"),
            per_replica_memory_mi_b=d.get("perReplicaMemoryMiB"),
            replicas=d.get("replicas"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.estimated_monthly_cost_usd is not None:
            out["estimatedMonthlyCostUsd"] = self.estimated_monthly_cost_usd
        if self.estimated_node_count is not None:
            out["estimatedNodeCount"] = self.estimated_node_count
        if self.per_replica_cpu_millicores is not None:
            out["perReplicaCPUMillicores"] = self.per_replica_cpu_millicores
        if self.per_replica_memory_mi_b is not None:
            out["perReplicaMemoryMiB"] = self.per_replica_memory_mi_b
        if self.replicas is not None:
            out["replicas"] = self.replicas
        return out
