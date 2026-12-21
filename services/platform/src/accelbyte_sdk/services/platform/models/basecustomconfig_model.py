# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BaseCustomConfig:
    """Base configuration for a custom payment gateway, including connection type and gRPC server address."""

    connection_type: str
    """Connect type: INSECURE, TLS, default is INSECURE"""
    grpc_server_address: str
    """Plugin grpc server address: <host>:<port>"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BaseCustomConfig":
        return cls(
            connection_type=d.get("connectionType"),
            grpc_server_address=d.get("grpcServerAddress"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.connection_type is not None:
            out["connectionType"] = self.connection_type
        if self.grpc_server_address is not None:
            out["grpcServerAddress"] = self.grpc_server_address
        return out
