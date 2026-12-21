# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .resourceaccesstunneltunnelinfo_model import ResourceaccesstunnelTunnelInfo


@dataclass(kw_only=True)
class ApimodelTunnelInfoResponse:
    """Response containing tunnel connection details for a NoSQL resource."""

    tunnel: ResourceaccesstunnelTunnelInfo

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelTunnelInfoResponse":
        return cls(
            tunnel=ResourceaccesstunnelTunnelInfo.from_dict(d["tunnel"])
            if d.get("tunnel")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.tunnel is not None:
            out["tunnel"] = self.tunnel.to_dict()
        return out
