# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsticket_model import ModelsTicket
from .modelsteam_model import ModelsTeam


@dataclass(kw_only=True)
class ModelsBackfillProposal:
    added_tickets: list[ModelsTicket] | None = None
    backfill_ticket_id: str | None = None
    created_at: str | None = None
    match_pool: str | None = None
    match_session_id: str | None = None
    proposal_id: str | None = None
    proposed_teams: list[ModelsTeam] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBackfillProposal":
        return cls(
            added_tickets=[
                ModelsTicket.from_dict(x) for x in d.get("AddedTickets") or []
            ],
            backfill_ticket_id=d.get("BackfillTicketID"),
            created_at=d.get("CreatedAt"),
            match_pool=d.get("MatchPool"),
            match_session_id=d.get("MatchSessionID"),
            proposal_id=d.get("ProposalID"),
            proposed_teams=[
                ModelsTeam.from_dict(x) for x in d.get("ProposedTeams") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.added_tickets is not None:
            out["AddedTickets"] = [x.to_dict() for x in self.added_tickets]
        if self.backfill_ticket_id is not None:
            out["BackfillTicketID"] = self.backfill_ticket_id
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.match_session_id is not None:
            out["MatchSessionID"] = self.match_session_id
        if self.proposal_id is not None:
            out["ProposalID"] = self.proposal_id
        if self.proposed_teams is not None:
            out["ProposedTeams"] = [x.to_dict() for x in self.proposed_teams]
        return out
