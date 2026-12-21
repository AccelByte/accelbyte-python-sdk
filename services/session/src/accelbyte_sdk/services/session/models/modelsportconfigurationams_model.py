# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPortConfigurationAMS:
    """Port configuration for a dedicated server managed by AMS."""

    name: str
    """Name of the port configuration entry."""
    protocol: str
    """Network protocol for this port."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPortConfigurationAMS":
        return cls(
            name=d.get("name"),
            protocol=d.get("protocol"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.protocol is not None:
            out["protocol"] = self.protocol
        return out
