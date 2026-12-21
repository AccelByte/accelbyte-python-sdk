# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsmatch_model import ModelsMatch


@dataclass(kw_only=True)
class ModelsBackfillTicket:
    created_at: str | None = None
    match_pool: str | None = None
    match_session_id: str | None = None
    match_session_version: int | None = None
    partial_match: ModelsMatch | None = None
    ticket_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBackfillTicket":
        return cls(
            created_at=d.get("CreatedAt"),
            match_pool=d.get("MatchPool"),
            match_session_id=d.get("MatchSessionID"),
            match_session_version=d.get("MatchSessionVersion"),
            partial_match=ModelsMatch.from_dict(d["PartialMatch"])
            if d.get("PartialMatch")
            else None,
            ticket_id=d.get("TicketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.match_session_id is not None:
            out["MatchSessionID"] = self.match_session_id
        if self.match_session_version is not None:
            out["MatchSessionVersion"] = self.match_session_version
        if self.partial_match is not None:
            out["PartialMatch"] = self.partial_match.to_dict()
        if self.ticket_id is not None:
            out["TicketID"] = self.ticket_id
        return out
