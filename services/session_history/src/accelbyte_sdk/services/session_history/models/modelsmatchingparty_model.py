# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspartymember_model import ModelsPartyMember


@dataclass(kw_only=True)
class ModelsMatchingParty:
    first_ticket_created_at: int
    party_attributes: dict[str, Any] | None = None
    party_id: str
    party_members: list[ModelsPartyMember]
    ticket_id: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMatchingParty":
        return cls(
            first_ticket_created_at=d.get("first_ticket_created_at"),
            party_attributes=d.get("party_attributes"),
            party_id=d.get("party_id"),
            party_members=[
                ModelsPartyMember.from_dict(x) for x in d.get("party_members") or []
            ],
            ticket_id=d.get("ticket_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.first_ticket_created_at is not None:
            out["first_ticket_created_at"] = self.first_ticket_created_at
        if self.party_attributes is not None:
            out["party_attributes"] = self.party_attributes
        if self.party_id is not None:
            out["party_id"] = self.party_id
        if self.party_members is not None:
            out["party_members"] = [x.to_dict() for x in self.party_members]
        if self.ticket_id is not None:
            out["ticket_id"] = self.ticket_id
        return out
