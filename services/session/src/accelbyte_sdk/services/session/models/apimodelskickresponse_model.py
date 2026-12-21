# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsuserresponse_model import ApimodelsUserResponse


@dataclass(kw_only=True)
class ApimodelsKickResponse:
    """Response after kicking a member from a party."""

    leader_id: str
    """AccelByte user ID of the current party leader."""
    members: list[ApimodelsUserResponse]
    """List of remaining party members after the kick."""
    party_id: str
    """Unique identifier of the party."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsKickResponse":
        return cls(
            leader_id=d.get("leaderID"),
            members=[
                ApimodelsUserResponse.from_dict(x) for x in d.get("members") or []
            ],
            party_id=d.get("partyID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leader_id is not None:
            out["leaderID"] = self.leader_id
        if self.members is not None:
            out["members"] = [x.to_dict() for x in self.members]
        if self.party_id is not None:
            out["partyID"] = self.party_id
        return out
