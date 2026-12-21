# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ResourceaccesstunnelTunnelInfo:
    """Connection details for accessing a NoSQL resource through an access tunnel."""

    endpoint: str
    """Endpoint address for the tunnel connection."""
    name: str
    """Name identifying the tunnel."""
    token: str
    """Authentication token for establishing the tunnel connection."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ResourceaccesstunnelTunnelInfo":
        return cls(
            endpoint=d.get("endpoint"),
            name=d.get("name"),
            token=d.get("token"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.endpoint is not None:
            out["endpoint"] = self.endpoint
        if self.name is not None:
            out["name"] = self.name
        if self.token is not None:
            out["token"] = self.token
        return out
