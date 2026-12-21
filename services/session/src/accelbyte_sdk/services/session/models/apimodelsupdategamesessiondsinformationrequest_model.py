# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdateGamesessionDSInformationRequest:
    """Request to update dedicated server information for a game session."""

    created_region: str
    """Region where the dedicated server runs."""
    deployment: str
    """DS deployment name for the dedicated server."""
    description: str
    ip: str
    """IP address of the dedicated server."""
    port: int
    """Port number on which the dedicated server is listening."""
    region: str
    """Region where the dedicated server is running."""
    server_id: str
    """Unique identifier of the dedicated server."""
    source: str
    """DS provider source. Valid values: DSMC, AMS, custom."""
    status: str
    """Dedicated server status. Valid values: NEED_TO_REQUEST,REQUESTED,PREPARING,AVAILABLE,FAILED_TO_REQUEST,DS_ERROR,DS_CANCELLED,ENDED,UNKNOWN."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsUpdateGamesessionDSInformationRequest":
        return cls(
            created_region=d.get("createdRegion"),
            deployment=d.get("deployment"),
            description=d.get("description"),
            ip=d.get("ip"),
            port=d.get("port"),
            region=d.get("region"),
            server_id=d.get("serverId"),
            source=d.get("source"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_region is not None:
            out["createdRegion"] = self.created_region
        if self.deployment is not None:
            out["deployment"] = self.deployment
        if self.description is not None:
            out["description"] = self.description
        if self.ip is not None:
            out["ip"] = self.ip
        if self.port is not None:
            out["port"] = self.port
        if self.region is not None:
            out["region"] = self.region
        if self.server_id is not None:
            out["serverId"] = self.server_id
        if self.source is not None:
            out["source"] = self.source
        if self.status is not None:
            out["status"] = self.status
        return out
