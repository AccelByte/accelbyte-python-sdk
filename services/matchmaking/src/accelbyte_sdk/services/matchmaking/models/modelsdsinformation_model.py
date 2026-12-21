# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsserver_model import ModelsServer


@dataclass(kw_only=True)
class ModelsDSInformation:
    """Dedicated server allocation information for a game session, including server details and provisioning status."""

    min_players: int
    """Number of players required before the system provisions the dedicated server."""
    requested_at: str
    """Timestamp of the dedicated server request. Format: ISO 8601 (RFC 3339)."""
    requested_regions: list[str]
    """Preferred regions for dedicated server allocation, in priority order."""
    server: ModelsServer
    status: str
    """Current provisioning status of the dedicated server."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDSInformation":
        return cls(
            min_players=d.get("MinPlayers"),
            requested_at=d.get("RequestedAt"),
            requested_regions=d.get("RequestedRegions", []),
            server=ModelsServer.from_dict(d["Server"]) if d.get("Server") else None,
            status=d.get("Status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.min_players is not None:
            out["MinPlayers"] = self.min_players
        if self.requested_at is not None:
            out["RequestedAt"] = self.requested_at
        if self.requested_regions is not None:
            out["RequestedRegions"] = self.requested_regions
        if self.server is not None:
            out["Server"] = self.server.to_dict()
        if self.status is not None:
            out["Status"] = self.status
        return out
