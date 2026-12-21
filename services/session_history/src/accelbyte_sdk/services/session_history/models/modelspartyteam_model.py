# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPartyTeam:
    party_id: str | None = None
    user_i_ds: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPartyTeam":
        return cls(
            party_id=d.get("PartyID"),
            user_i_ds=d.get("UserIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.party_id is not None:
            out["PartyID"] = self.party_id
        if self.user_i_ds is not None:
            out["UserIDs"] = self.user_i_ds
        return out
