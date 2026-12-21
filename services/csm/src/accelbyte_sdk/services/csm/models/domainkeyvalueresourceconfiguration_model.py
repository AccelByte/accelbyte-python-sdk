# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainKeyValueResourceConfiguration:
    cluster_name: str
    """Name for the Key-Value cluster."""
    max_data_storage_gb: int
    """Maximum data storage for the cluster, in gigabytes."""
    max_ecpu_per_second: int
    """Maximum elastic compute units (ECPU) per second for the cluster."""
    profile_name: str
    """Name of the configuration profile applied to the cluster."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainKeyValueResourceConfiguration":
        return cls(
            cluster_name=d.get("clusterName"),
            max_data_storage_gb=d.get("maxDataStorageGB"),
            max_ecpu_per_second=d.get("maxECPUPerSecond"),
            profile_name=d.get("profileName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cluster_name is not None:
            out["clusterName"] = self.cluster_name
        if self.max_data_storage_gb is not None:
            out["maxDataStorageGB"] = self.max_data_storage_gb
        if self.max_ecpu_per_second is not None:
            out["maxECPUPerSecond"] = self.max_ecpu_per_second
        if self.profile_name is not None:
            out["profileName"] = self.profile_name
        return out
