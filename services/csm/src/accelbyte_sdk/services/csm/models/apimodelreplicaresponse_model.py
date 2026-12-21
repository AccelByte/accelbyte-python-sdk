# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelReplicaResponse:
    """Replica count configuration for the extend app."""

    current_replica: int | None = None
    """Current number of running replicas."""
    max_replica: int | None = None
    """Maximum number of replicas for the app."""
    min_replica: int | None = None
    """Minimum number of replicas for the app."""
    replica_limit: int | None = None
    """Replica count limit for the app."""
    rollout_ready_replicas: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelReplicaResponse":
        return cls(
            current_replica=d.get("currentReplica"),
            max_replica=d.get("maxReplica"),
            min_replica=d.get("minReplica"),
            replica_limit=d.get("replicaLimit"),
            rollout_ready_replicas=d.get("rolloutReadyReplicas"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_replica is not None:
            out["currentReplica"] = self.current_replica
        if self.max_replica is not None:
            out["maxReplica"] = self.max_replica
        if self.min_replica is not None:
            out["minReplica"] = self.min_replica
        if self.replica_limit is not None:
            out["replicaLimit"] = self.replica_limit
        if self.rollout_ready_replicas is not None:
            out["rolloutReadyReplicas"] = self.rollout_ready_replicas
        return out
