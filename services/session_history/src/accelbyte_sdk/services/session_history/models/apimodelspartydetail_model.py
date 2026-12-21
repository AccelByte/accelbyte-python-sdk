# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelspartyhistory_model import ApimodelsPartyHistory
from .modelsparty_model import ModelsParty


@dataclass(kw_only=True)
class ApimodelsPartyDetail:
    created_at: str
    histories: list[ApimodelsPartyHistory]
    joinability: str
    last_data: ModelsParty
    leader_id: str
    namespace: str
    party_session_id: str
    session_template: str
    updated_at: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPartyDetail":
        return cls(
            created_at=d.get("created_at"),
            histories=[
                ApimodelsPartyHistory.from_dict(x) for x in d.get("histories") or []
            ],
            joinability=d.get("joinability"),
            last_data=ModelsParty.from_dict(d["last_data"])
            if d.get("last_data")
            else None,
            leader_id=d.get("leader_id"),
            namespace=d.get("namespace"),
            party_session_id=d.get("partySessionID"),
            session_template=d.get("session_template"),
            updated_at=d.get("updated_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.histories is not None:
            out["histories"] = [x.to_dict() for x in self.histories]
        if self.joinability is not None:
            out["joinability"] = self.joinability
        if self.last_data is not None:
            out["last_data"] = self.last_data.to_dict()
        if self.leader_id is not None:
            out["leader_id"] = self.leader_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.party_session_id is not None:
            out["partySessionID"] = self.party_session_id
        if self.session_template is not None:
            out["session_template"] = self.session_template
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        return out
