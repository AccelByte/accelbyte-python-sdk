# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIDSHostConfigurationParameters:
    """Parameters that identify a host instance and its server density."""

    instance_id: str
    """Unique identifier for the host instance."""
    servers_per_vm: int
    """Number of dedicated servers that can run on the host instance."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIDSHostConfigurationParameters":
        return cls(
            instance_id=d.get("instanceId"),
            servers_per_vm=d.get("serversPerVm"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.instance_id is not None:
            out["instanceId"] = self.instance_id
        if self.servers_per_vm is not None:
            out["serversPerVm"] = self.servers_per_vm
        return out
