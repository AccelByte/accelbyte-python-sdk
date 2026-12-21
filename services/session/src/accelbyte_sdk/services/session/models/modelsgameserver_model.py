# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsportconfigurationams_model import ModelsPortConfigurationAMS


@dataclass(kw_only=True)
class ModelsGameServer:
    """Dedicated game server details including network information and status."""

    alternate_ips: list[str] | None = None
    """List of alternate IP addresses for the dedicated server."""
    ams_protocol: list[ModelsPortConfigurationAMS] | None = None
    """List of AMS protocol configurations for this server."""
    custom_attribute: str
    """Custom attribute string for the dedicated server."""
    deployment: str | None = None
    """DS deployment name associated with this server."""
    description: str | None = None
    extend_region: str | None = None
    """Extend region hosting the dedicated server."""
    game_version: str | None = None
    """Game version running on the dedicated server."""
    image_version: str | None = None
    """Container image version used for the dedicated server."""
    ip: str | None = None
    """IP address of the dedicated server."""
    is_override_game_version: bool
    """Whether the game version is overriding the deployment default. Defaults to false."""
    last_update: str
    """Timestamp when the server record was last updated. Format: ISO 8601 (RFC 3339)."""
    namespace: str
    """Game namespace the dedicated server belongs to."""
    pod_name: str | None = None
    """Kubernetes pod name of the dedicated server container."""
    port: int | None = None
    """Primary port number on which the dedicated server is listening."""
    ports: dict[str, int] | None = None
    """Map of named ports available on the dedicated server."""
    protocol: str | None = None
    """Network protocol used by the dedicated server."""
    provider: str | None = None
    """DS provider hosting this server. Valid values: DSMC, AMS, custom."""
    region: str
    """Region where the dedicated server runs."""
    session_id: str
    """Unique identifier of the game session this server serves."""
    source: str
    """DS source identifier."""
    status: str
    """Current status of the dedicated server. Valid values: READY, BUSY, UNREACHABLE, ACTIVE."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameServer":
        return cls(
            alternate_ips=d.get("alternate_ips", []),
            ams_protocol=[
                ModelsPortConfigurationAMS.from_dict(x)
                for x in d.get("ams_protocol") or []
            ],
            custom_attribute=d.get("custom_attribute"),
            deployment=d.get("deployment"),
            description=d.get("description"),
            extend_region=d.get("extend_region"),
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
            source=d.get("source"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.alternate_ips is not None:
            out["alternate_ips"] = self.alternate_ips
        if self.ams_protocol is not None:
            out["ams_protocol"] = [x.to_dict() for x in self.ams_protocol]
        if self.custom_attribute is not None:
            out["custom_attribute"] = self.custom_attribute
        if self.deployment is not None:
            out["deployment"] = self.deployment
        if self.description is not None:
            out["description"] = self.description
        if self.extend_region is not None:
            out["extend_region"] = self.extend_region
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
        if self.source is not None:
            out["source"] = self.source
        if self.status is not None:
            out["status"] = self.status
        return out
