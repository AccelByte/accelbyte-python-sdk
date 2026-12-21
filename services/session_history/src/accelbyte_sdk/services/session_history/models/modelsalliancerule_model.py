# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAllianceRule:
    """Alliance size constraints used during matchmaking, specifying team count and players per team for a valid match."""

    max_number: int
    """Upper limit on the number of alliances (teams) in the match."""
    min_number: int
    """Lower limit on the number of alliances (teams) needed to form a match."""
    player_max_number: int
    """Upper limit on players per alliance in the match."""
    player_min_number: int
    """Lower limit on players per alliance needed to form a match."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAllianceRule":
        return cls(
            max_number=d.get("max_number"),
            min_number=d.get("min_number"),
            player_max_number=d.get("player_max_number"),
            player_min_number=d.get("player_min_number"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_number is not None:
            out["max_number"] = self.max_number
        if self.min_number is not None:
            out["min_number"] = self.min_number
        if self.player_max_number is not None:
            out["player_max_number"] = self.player_max_number
        if self.player_min_number is not None:
            out["player_min_number"] = self.player_min_number
        return out
