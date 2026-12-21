# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIPortConfiguration:
    """Named port configuration exposed by a server or image."""

    name: str
    """Name of the configured port."""
    protocol: str
    """Network protocol used by the port."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIPortConfiguration":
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
