# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsmatchmakinghistory_model import ApimodelsMatchmakingHistory


@dataclass(kw_only=True)
class ApimodelsMatchmakingDetail:
    created_at: str | None = None
    expired_at: str | None = None
    game_session_id: str | None = None
    histories: list[ApimodelsMatchmakingHistory] | None = None
    match_pool: str | None = None
    match_rule: str | None = None
    namespace: str | None = None
    party_session_id: str | None = None
    rule_set: dict[str, Any] | None = None
    ticket_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsMatchmakingDetail":
        return cls(
            created_at=d.get("createdAt"),
            expired_at=d.get("expiredAt"),
            game_session_id=d.get("gameSessionID"),
            histories=[
                ApimodelsMatchmakingHistory.from_dict(x)
                for x in d.get("histories") or []
            ],
            match_pool=d.get("matchPool"),
            match_rule=d.get("matchRule"),
            namespace=d.get("namespace"),
            party_session_id=d.get("partySessionID"),
            rule_set=d.get("ruleSet"),
            ticket_id=d.get("ticketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.game_session_id is not None:
            out["gameSessionID"] = self.game_session_id
        if self.histories is not None:
            out["histories"] = [x.to_dict() for x in self.histories]
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.match_rule is not None:
            out["matchRule"] = self.match_rule
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.party_session_id is not None:
            out["partySessionID"] = self.party_session_id
        if self.rule_set is not None:
            out["ruleSet"] = self.rule_set
        if self.ticket_id is not None:
            out["ticketID"] = self.ticket_id
        return out
