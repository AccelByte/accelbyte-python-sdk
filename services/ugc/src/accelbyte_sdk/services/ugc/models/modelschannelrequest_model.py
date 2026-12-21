# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsChannelRequest:
    """Channel creation or update parameters."""

    id_: str | None = None
    """Unique identifier for the channel."""
    name: str
    """Name of the channel."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChannelRequest":
        return cls(
            id_=d.get("id"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        return out
