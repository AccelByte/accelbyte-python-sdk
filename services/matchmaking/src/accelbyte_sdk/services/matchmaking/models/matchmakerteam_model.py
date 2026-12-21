# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .matchmakerparty_model import MatchmakerParty


@dataclass(kw_only=True)
class MatchmakerTeam:
    """A team formed by the matchmaker, as tracked in the matchmaker's internal record."""

    parties: list[MatchmakerParty] | None = None
    """Parties assigned to this team."""
    team_id: str | None = None
    """Unique identifier for the team."""
    user_i_ds: list[str] | None = None
    """User IDs of all players on this team."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MatchmakerTeam":
        return cls(
            parties=[MatchmakerParty.from_dict(x) for x in d.get("Parties") or []],
            team_id=d.get("TeamID"),
            user_i_ds=d.get("UserIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.parties is not None:
            out["Parties"] = [x.to_dict() for x in self.parties]
        if self.team_id is not None:
            out["TeamID"] = self.team_id
        if self.user_i_ds is not None:
            out["UserIDs"] = self.user_i_ds
        return out
