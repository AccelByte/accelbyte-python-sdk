# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIDSHostConfiguration:
    """Dedicated server host configuration details."""

    instance_id: str
    """Unique identifier for the host instance."""
    instance_provider: str
    """Infrastructure provider that hosts the instance."""
    instance_type: str
    """Instance type used for the host machine."""
    servers_per_vm: int
    """Number of dedicated servers that can run on each virtual machine."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIDSHostConfiguration":
        return cls(
            instance_id=d.get("instanceId"),
            instance_provider=d.get("instanceProvider"),
            instance_type=d.get("instanceType"),
            servers_per_vm=d.get("serversPerVm"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.instance_id is not None:
            out["instanceId"] = self.instance_id
        if self.instance_provider is not None:
            out["instanceProvider"] = self.instance_provider
        if self.instance_type is not None:
            out["instanceType"] = self.instance_type
        if self.servers_per_vm is not None:
            out["serversPerVm"] = self.servers_per_vm
        return out
