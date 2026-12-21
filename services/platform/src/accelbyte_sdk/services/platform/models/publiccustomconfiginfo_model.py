# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .basetlsconfig_model import BaseTLSConfig


@dataclass(kw_only=True)
class PublicCustomConfigInfo:
    """Public-facing custom configuration for a namespace."""

    connection_type: str
    """Connect type: INSECURE, TLS, default is INSECURE"""
    grpc_server_address: str
    """Plugin grpc server address: <host>:<port>"""
    tls_config: BaseTLSConfig | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PublicCustomConfigInfo":
        return cls(
            connection_type=d.get("connectionType"),
            grpc_server_address=d.get("grpcServerAddress"),
            tls_config=BaseTLSConfig.from_dict(d["tlsConfig"])
            if d.get("tlsConfig")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.connection_type is not None:
            out["connectionType"] = self.connection_type
        if self.grpc_server_address is not None:
            out["grpcServerAddress"] = self.grpc_server_address
        if self.tls_config is not None:
            out["tlsConfig"] = self.tls_config.to_dict()
        return out
