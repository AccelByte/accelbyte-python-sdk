# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCustomConfig:
    """Configuration for a CUSTOM-type extend plugin using a gRPC connection."""

    grpc_address: str
    """Address of the gRPC server to call (host:port)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCustomConfig":
        return cls(
            grpc_address=d.get("GRPCAddress"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.grpc_address is not None:
            out["GRPCAddress"] = self.grpc_address
        return out
