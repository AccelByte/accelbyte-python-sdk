# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiportconfiguration_model import APIPortConfiguration


@dataclass(kw_only=True)
class APIFleetServerInfoResponse:
    """Detailed information about a fleet server."""

    created_at: str
    fleet_id: str
    """Unique identifier for the fleet associated with the server."""
    fleet_name: str
    """Name of the fleet associated with the server."""
    image_cmd: str
    """Command used to launch the server image."""
    image_id: str
    """Unique identifier for the image running on the server."""
    instance_type: str
    """Instance type used to host the server."""
    ip_address: str
    """IP address assigned to the server."""
    port_configuration: list[APIPortConfiguration]
    """Configured port mappings for the server."""
    ports: dict[str, int]
    """Named ports exposed by the server."""
    region: str
    """Region where the server is running."""
    server_configuration: str
    """Server configuration name associated with the server."""
    server_id: str
    """Unique identifier for the server."""
    session_id: str
    """Unique identifier for the session using the server."""
    status: str
    """Current status of the server."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetServerInfoResponse":
        return cls(
            created_at=d.get("createdAt"),
            fleet_id=d.get("fleetId"),
            fleet_name=d.get("fleetName"),
            image_cmd=d.get("imageCmd"),
            image_id=d.get("imageId"),
            instance_type=d.get("instanceType"),
            ip_address=d.get("ipAddress"),
            port_configuration=[
                APIPortConfiguration.from_dict(x)
                for x in d.get("portConfiguration") or []
            ],
            ports=d.get("ports"),
            region=d.get("region"),
            server_configuration=d.get("serverConfiguration"),
            server_id=d.get("serverId"),
            session_id=d.get("sessionId"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.fleet_id is not None:
            out["fleetId"] = self.fleet_id
        if self.fleet_name is not None:
            out["fleetName"] = self.fleet_name
        if self.image_cmd is not None:
            out["imageCmd"] = self.image_cmd
        if self.image_id is not None:
            out["imageId"] = self.image_id
        if self.instance_type is not None:
            out["instanceType"] = self.instance_type
        if self.ip_address is not None:
            out["ipAddress"] = self.ip_address
        if self.port_configuration is not None:
            out["portConfiguration"] = [x.to_dict() for x in self.port_configuration]
        if self.ports is not None:
            out["ports"] = self.ports
        if self.region is not None:
            out["region"] = self.region
        if self.server_configuration is not None:
            out["serverConfiguration"] = self.server_configuration
        if self.server_id is not None:
            out["serverId"] = self.server_id
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        if self.status is not None:
            out["status"] = self.status
        return out
