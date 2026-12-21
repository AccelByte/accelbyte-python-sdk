# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPartyMembers:
    """Party membership record associating a party with its member user IDs."""

    party_id: str | None = None
    """Unique identifier of the party."""
    user_i_ds: list[str] | None = None
    """List of AccelByte user IDs belonging to the party."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPartyMembers":
        return cls(
            party_id=d.get("partyID"),
            user_i_ds=d.get("userIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.party_id is not None:
            out["partyID"] = self.party_id
        if self.user_i_ds is not None:
            out["userIDs"] = self.user_i_ds
        return out
