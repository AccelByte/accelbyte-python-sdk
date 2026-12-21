# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainKeyValueClusterConfig:
    max_cluster_per_studio_private_cloud: int
    """Maximum number of clusters allowed per studio on private cloud."""
    max_cluster_per_studio_shared_cloud: int
    """Maximum number of clusters allowed per studio on shared cloud."""
    max_integration_per_cluster: int
    """Maximum number of app integrations allowed per cluster."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainKeyValueClusterConfig":
        return cls(
            max_cluster_per_studio_private_cloud=d.get(
                "max_cluster_per_studio_private_cloud"
            ),
            max_cluster_per_studio_shared_cloud=d.get(
                "max_cluster_per_studio_shared_cloud"
            ),
            max_integration_per_cluster=d.get("max_integration_per_cluster"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_cluster_per_studio_private_cloud is not None:
            out[
                "max_cluster_per_studio_private_cloud"
            ] = self.max_cluster_per_studio_private_cloud
        if self.max_cluster_per_studio_shared_cloud is not None:
            out[
                "max_cluster_per_studio_shared_cloud"
            ] = self.max_cluster_per_studio_shared_cloud
        if self.max_integration_per_cluster is not None:
            out["max_integration_per_cluster"] = self.max_integration_per_cluster
        return out
