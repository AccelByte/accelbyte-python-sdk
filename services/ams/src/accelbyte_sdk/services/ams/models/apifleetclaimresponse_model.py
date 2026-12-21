# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetClaimResponse:
    """Connection details for a successfully claimed fleet."""

    fleet_id: str
    """Unique identifier for the claimed fleet."""
    ip: str
    """IP address used to connect to the claimed fleet."""
    ports: dict[str, int]
    """Named ports exposed by the claimed fleet."""
    region: str
    """Region where the client claimed the fleet."""
    server_id: str
    """Unique identifier for the server assigned to the claimed fleet."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetClaimResponse":
        return cls(
            fleet_id=d.get("fleetId"),
            ip=d.get("ip"),
            ports=d.get("ports"),
            region=d.get("region"),
            server_id=d.get("serverId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.fleet_id is not None:
            out["fleetId"] = self.fleet_id
        if self.ip is not None:
            out["ip"] = self.ip
        if self.ports is not None:
            out["ports"] = self.ports
        if self.region is not None:
            out["region"] = self.region
        if self.server_id is not None:
            out["serverId"] = self.server_id
        return out
