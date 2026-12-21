# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .tlsconfig_model import TLSConfig


@dataclass(kw_only=True)
class GrpcServerInfo:
    """Connection details for a gRPC server, including address, connection type, and TLS configuration."""

    address: str | None = None
    """Host and port address of the gRPC server."""
    connection_type_enum: str | None = None
    """Connection security type. Valid values: INSECURE, TLS."""
    status: str | None = None
    """Current connection status of the gRPC server."""
    tls_config: TLSConfig | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GrpcServerInfo":
        return cls(
            address=d.get("address"),
            connection_type_enum=d.get("connectionTypeEnum"),
            status=d.get("status"),
            tls_config=TLSConfig.from_dict(d["tlsConfig"])
            if d.get("tlsConfig")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.address is not None:
            out["address"] = self.address
        if self.connection_type_enum is not None:
            out["connectionTypeEnum"] = self.connection_type_enum
        if self.status is not None:
            out["status"] = self.status
        if self.tls_config is not None:
            out["tlsConfig"] = self.tls_config.to_dict()
        return out
