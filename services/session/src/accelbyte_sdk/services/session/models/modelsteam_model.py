# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspartymembers_model import ModelsPartyMembers


@dataclass(kw_only=True)
class ModelsTeam:
    """Team configuration within a game session."""

    parties: list[ModelsPartyMembers] | None = None
    """List of party IDs assigned to this team."""
    team_id: str | None = None
    """Unique identifier of the team."""
    user_i_ds: list[str] | None = None
    """List of AccelByte user IDs on this team."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTeam":
        return cls(
            parties=[ModelsPartyMembers.from_dict(x) for x in d.get("parties") or []],
            team_id=d.get("teamID"),
            user_i_ds=d.get("userIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.parties is not None:
            out["parties"] = [x.to_dict() for x in self.parties]
        if self.team_id is not None:
            out["teamID"] = self.team_id
        if self.user_i_ds is not None:
            out["userIDs"] = self.user_i_ds
        return out
