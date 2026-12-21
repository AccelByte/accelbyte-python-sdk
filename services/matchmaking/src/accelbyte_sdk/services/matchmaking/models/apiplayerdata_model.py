# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIPlayerData:
    """Player-specific data attached to a match ticket, including identity and matchmaking attributes."""

    attributes: dict[str, Any] | None = None
    """Arbitrary key-value matchmaking attributes for the player."""
    party_id: str | None = None
    """Unique identifier for the party this player belongs to."""
    player_id: str | None = None
    """Unique identifier for the player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIPlayerData":
        return cls(
            attributes=d.get("attributes"),
            party_id=d.get("partyID"),
            player_id=d.get("playerID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.party_id is not None:
            out["partyID"] = self.party_id
        if self.player_id is not None:
            out["playerID"] = self.player_id
        return out
