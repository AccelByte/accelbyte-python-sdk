# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspartyteam_model import ModelsPartyTeam


@dataclass(kw_only=True)
class ModelsTeam:
    parties: list[ModelsPartyTeam] | None = None
    team_id: str | None = None
    user_i_ds: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTeam":
        return cls(
            parties=[ModelsPartyTeam.from_dict(x) for x in d.get("Parties") or []],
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
