# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayerPlayerData:
    """Player-specific data used by the matchmaker, including identity, party assignment, and matchmaking attributes."""

    attributes: dict[str, Any]
    """Arbitrary key-value matchmaking attributes for the player."""
    party_id: str
    """Unique identifier for the party this player belongs to."""
    platform_id: str
    """Third-party platform identifier."""
    player_id: str
    """Unique identifier for the player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlayerPlayerData":
        return cls(
            attributes=d.get("Attributes"),
            party_id=d.get("PartyID"),
            platform_id=d.get("PlatformID"),
            player_id=d.get("PlayerID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["Attributes"] = self.attributes
        if self.party_id is not None:
            out["PartyID"] = self.party_id
        if self.platform_id is not None:
            out["PlatformID"] = self.platform_id
        if self.player_id is not None:
            out["PlayerID"] = self.player_id
        return out
