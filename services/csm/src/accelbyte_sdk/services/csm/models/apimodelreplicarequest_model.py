# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelReplicaRequest:
    """Replica count request for the extend app."""

    max_replica: int | None = None
    """Maximum number of replicas for the app."""
    min_replica: int | None = None
    """Minimum number of replicas for the app."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelReplicaRequest":
        return cls(
            max_replica=d.get("maxReplica"),
            min_replica=d.get("minReplica"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_replica is not None:
            out["maxReplica"] = self.max_replica
        if self.min_replica is not None:
            out["minReplica"] = self.min_replica
        return out
