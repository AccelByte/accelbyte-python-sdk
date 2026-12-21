# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIQoSServer:
    """Quality-of-service server details."""

    alias: str
    """Alias used to identify the QoS server."""
    ip: str
    """IP address of the QoS server."""
    last_update: str
    port: int
    """Port used to access the QoS server."""
    region: str
    """Region where the QoS server runs."""
    status: str
    """Current status of the QoS server."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIQoSServer":
        return cls(
            alias=d.get("alias"),
            ip=d.get("ip"),
            last_update=d.get("last_update"),
            port=d.get("port"),
            region=d.get("region"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.alias is not None:
            out["alias"] = self.alias
        if self.ip is not None:
            out["ip"] = self.ip
        if self.last_update is not None:
            out["last_update"] = self.last_update
        if self.port is not None:
            out["port"] = self.port
        if self.region is not None:
            out["region"] = self.region
        if self.status is not None:
            out["status"] = self.status
        return out
