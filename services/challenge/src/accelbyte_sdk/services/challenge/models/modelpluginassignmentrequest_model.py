# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPluginAssignmentRequest:
    """Request to create or update the assignment plugin configuration for a namespace."""

    app_name: str | None = None
    """Name of the AccelByte-hosted app implementing the assignment plugin. Required when extendType is APP."""
    extend_type: str
    """Plugin hosting type. Valid values: APP (AccelByte-hosted), CUSTOM (gRPC server)."""
    grpc_server_address: str | None = None
    """gRPC server address for the custom assignment plugin. Required when extendType is CUSTOM."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPluginAssignmentRequest":
        return cls(
            app_name=d.get("appName"),
            extend_type=d.get("extendType"),
            grpc_server_address=d.get("grpcServerAddress"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.extend_type is not None:
            out["extendType"] = self.extend_type
        if self.grpc_server_address is not None:
            out["grpcServerAddress"] = self.grpc_server_address
        return out
