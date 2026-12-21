# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiteam_model import APITeam
from .apiticket_model import APITicket


@dataclass(kw_only=True)
class APIBackfillProposalResponse:
    """Proposed backfill match for an active backfill ticket."""

    backfill_ticket_id: str | None = None
    """Unique identifier of the backfill ticket this proposal belongs to."""
    created_at: str | None = None
    """Timestamp of backfill proposal creation. Format: ISO 8601 (RFC 3339)."""
    match_pool: str | None = None
    """Name of the match pool for this backfill proposal."""
    match_session_id: str | None = None
    """Unique identifier of the game session associated with this proposal."""
    proposal_id: str | None = None
    """Unique identifier of this backfill proposal."""
    proposed_teams: list[APITeam] | None = None
    """Proposed team assignments for the backfill match."""
    tickets: list[APITicket] | None = None
    """Tickets included in this backfill proposal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIBackfillProposalResponse":
        return cls(
            backfill_ticket_id=d.get("backfillTicketID"),
            created_at=d.get("createdAt"),
            match_pool=d.get("matchPool"),
            match_session_id=d.get("matchSessionID"),
            proposal_id=d.get("proposalID"),
            proposed_teams=[APITeam.from_dict(x) for x in d.get("proposedTeams") or []],
            tickets=[APITicket.from_dict(x) for x in d.get("tickets") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_ticket_id is not None:
            out["backfillTicketID"] = self.backfill_ticket_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.match_session_id is not None:
            out["matchSessionID"] = self.match_session_id
        if self.proposal_id is not None:
            out["proposalID"] = self.proposal_id
        if self.proposed_teams is not None:
            out["proposedTeams"] = [x.to_dict() for x in self.proposed_teams]
        if self.tickets is not None:
            out["tickets"] = [x.to_dict() for x in self.tickets]
        return out
