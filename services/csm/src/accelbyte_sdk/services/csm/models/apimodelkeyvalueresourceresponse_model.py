# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainkeyvalueresourceconfiguration_model import (
    DomainKeyValueResourceConfiguration,
)


@dataclass(kw_only=True)
class ApimodelKeyValueResourceResponse:
    cluster_name: str
    """Name of the Key-Value cluster."""
    configuration: DomainKeyValueResourceConfiguration
    engine: str
    """Key-Value engine backing the cluster, such as Valkey."""
    hostnames: str
    """Connection hostnames for the cluster."""
    last_rotated_at: str
    """Timestamp when the cluster credentials were last rotated. Format: ISO 8601 (RFC 3339)."""
    platform_name: str
    """Cloud platform hosting the cluster, such as AWS."""
    region: str
    """Cloud region where the cluster is provisioned."""
    resource_id: str
    """Unique identifier for the Key-Value cluster."""
    resource_name: str
    """Name of the provisioned resource."""
    resource_type: str
    """Type of managed resource."""
    status: str
    """Current provisioning status of the cluster."""
    status_message: str
    """Human-readable message describing the current status."""
    studio_name: str
    """Studio namespace the cluster belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelKeyValueResourceResponse":
        return cls(
            cluster_name=d.get("clusterName"),
            configuration=DomainKeyValueResourceConfiguration.from_dict(
                d["configuration"]
            )
            if d.get("configuration")
            else None,
            engine=d.get("engine"),
            hostnames=d.get("hostnames"),
            last_rotated_at=d.get("lastRotatedAt"),
            platform_name=d.get("platformName"),
            region=d.get("region"),
            resource_id=d.get("resourceId"),
            resource_name=d.get("resourceName"),
            resource_type=d.get("resourceType"),
            status=d.get("status"),
            status_message=d.get("statusMessage"),
            studio_name=d.get("studioName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cluster_name is not None:
            out["clusterName"] = self.cluster_name
        if self.configuration is not None:
            out["configuration"] = self.configuration.to_dict()
        if self.engine is not None:
            out["engine"] = self.engine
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
        if self.status_message is not None:
            out["statusMessage"] = self.status_message
        if self.studio_name is not None:
            out["studioName"] = self.studio_name
        return out
