# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPluginAssignmentCustomConfig:
    """Configuration for a custom gRPC-based assignment plugin."""

    grpc_server_address: str
    """gRPC server address for the custom assignment plugin."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPluginAssignmentCustomConfig":
        return cls(
            grpc_server_address=d.get("grpcServerAddress"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.grpc_server_address is not None:
            out["grpcServerAddress"] = self.grpc_server_address
        return out
