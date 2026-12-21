# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .nosqlresourcenosqlresourceconfiguration_model import (
    NosqlresourceNoSQLResourceConfiguration,
)


@dataclass(kw_only=True)
class ApimodelNoSQLResourceResponse:
    """Details of a NoSQL cluster resource."""

    configuration: NosqlresourceNoSQLResourceConfiguration | None = None
    engine_version: str | None = None
    hostnames: str | None = None
    """List of hostnames for connecting to the cluster."""
    last_rotated_at: str | None = None
    """Timestamp of the last credential rotation. Format: ISO 8601."""
    platform_name: str
    """Name of the cloud platform hosting the cluster."""
    region: str | None = None
    """Cloud region where the cluster is deployed."""
    resource_id: str
    """Unique identifier of the cluster resource."""
    resource_name: str
    """Name of the cluster resource."""
    resource_type: str
    """Type of NoSQL resource."""
    status: str
    """Current state of the cluster. Valid values: `available`, `creating`, `updating`, `starting`, `stopping`, `stopped`, `deleting`, `maintenance`, `failed`, `unknown`."""
    studio_name: str
    """Studio namespace that owns the cluster."""
    tls_enabled: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelNoSQLResourceResponse":
        return cls(
            configuration=NosqlresourceNoSQLResourceConfiguration.from_dict(
                d["configuration"]
            )
            if d.get("configuration")
            else None,
            engine_version=d.get("engineVersion"),
            hostnames=d.get("hostnames"),
            last_rotated_at=d.get("lastRotatedAt"),
            platform_name=d.get("platformName"),
            region=d.get("region"),
            resource_id=d.get("resourceId"),
            resource_name=d.get("resourceName"),
            resource_type=d.get("resourceType"),
            status=d.get("status"),
            studio_name=d.get("studioName"),
            tls_enabled=d.get("tlsEnabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.configuration is not None:
            out["configuration"] = self.configuration.to_dict()
        if self.engine_version is not None:
            out["engineVersion"] = self.engine_version
        if self.hostnames is not None:
            out["hostnames"] = self.hostnames
        if self.last_rotated_at is not None:
            out["lastRotatedAt"] = self.last_rotated_at
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.region is not None:
            out["region"] = self.region
        if self.resource_id is not None:
            out["resourceId"] = self.resource_id
        if self.resource_name is not None:
            out["resourceName"] = self.resource_name
        if self.resource_type is not None:
            out["resourceType"] = self.resource_type
        if self.status is not None:
            out["status"] = self.status
        if self.studio_name is not None:
            out["studioName"] = self.studio_name
        if self.tls_enabled is not None:
            out["tlsEnabled"] = self.tls_enabled
        return out
