# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsServer:
    """Dedicated server instance details, including network address, deployment configuration, and current status."""

    alternate_ips: list[str]
    """Alternate IP addresses for the server."""
    custom_attribute: str
    """Custom attribute string set on the server at provisioning time."""
    deployment: str
    """Deployment configuration name used to provision this server."""
    game_version: str
    """Game version running on the server."""
    image_version: str
    """Container image version used to run the server."""
    ip: str
    """Primary IP address of the server."""
    is_override_game_version: bool
    """Whether the game version on this server overrides the default deployment version."""
    last_update: str
    """Timestamp when the server record was last updated. Format: ISO 8601 (RFC 3339)."""
    namespace: str
    """Namespace the server belongs to."""
    pod_name: str
    """Kubernetes pod name for the dedicated server instance."""
    port: int
    """Primary network port the server listens on."""
    ports: dict[str, int]
    """Map of named port labels to port numbers exposed by the server."""
    protocol: str
    """Network protocol used by the server."""
    provider: str
    """Cloud or infrastructure provider hosting the server."""
    region: str
    """Deployment region hosting the server."""
    session_id: str
    """Unique identifier for the session this server is hosting."""
    status: str
    """Current operational status of the dedicated server."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsServer":
        return cls(
            alternate_ips=d.get("alternate_ips", []),
            custom_attribute=d.get("custom_attribute"),
            deployment=d.get("deployment"),
            game_version=d.get("game_version"),
            image_version=d.get("image_version"),
            ip=d.get("ip"),
            is_override_game_version=d.get("is_override_game_version"),
            last_update=d.get("last_update"),
            namespace=d.get("namespace"),
            pod_name=d.get("pod_name"),
            port=d.get("port"),
            ports=d.get("ports"),
            protocol=d.get("protocol"),
            provider=d.get("provider"),
            region=d.get("region"),
            session_id=d.get("session_id"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.alternate_ips is not None:
            out["alternate_ips"] = self.alternate_ips
        if self.custom_attribute is not None:
            out["custom_attribute"] = self.custom_attribute
        if self.deployment is not None:
            out["deployment"] = self.deployment
        if self.game_version is not None:
            out["game_version"] = self.game_version
        if self.image_version is not None:
            out["image_version"] = self.image_version
        if self.ip is not None:
            out["ip"] = self.ip
        if self.is_override_game_version is not None:
            out["is_override_game_version"] = self.is_override_game_version
        if self.last_update is not None:
            out["last_update"] = self.last_update
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pod_name is not None:
            out["pod_name"] = self.pod_name
        if self.port is not None:
            out["port"] = self.port
        if self.ports is not None:
            out["ports"] = self.ports
        if self.protocol is not None:
            out["protocol"] = self.protocol
        if self.provider is not None:
            out["provider"] = self.provider
        if self.region is not None:
            out["region"] = self.region
        if self.session_id is not None:
            out["session_id"] = self.session_id
        if self.status is not None:
            out["status"] = self.status
        return out
