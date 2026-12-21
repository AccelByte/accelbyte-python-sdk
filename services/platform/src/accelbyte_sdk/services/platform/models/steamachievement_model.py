# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamAchievement:
    """Steam achievement identifier and unlock value."""

    id_: str | None = None
    """Steam achievement ID."""
    value: int | None = None
    """Achievement unlock value (1 to unlock, 0 to lock)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamAchievement":
        return cls(
            id_=d.get("id"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.value is not None:
            out["value"] = self.value
        return out
