# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayTimeResponse:
    """Total Steam playtime for a player in a specific game."""

    total_playtime: float
    """Total time the player has spent in the game, in minutes."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlayTimeResponse":
        return cls(
            total_playtime=d.get("total_playtime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.total_playtime is not None:
            out["total_playtime"] = self.total_playtime
        return out
