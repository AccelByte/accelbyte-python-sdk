# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .matchmakerproposedproposal_model import MatchmakerProposedProposal
from .matchmakerticket_model import MatchmakerTicket


@dataclass(kw_only=True)
class MatchmakerMatchTicketRecord:
    """Persistent record of a match ticket stored by the matchmaker, including its current state and associated session."""

    created_at: str
    """Timestamp of ticket creation. Format: ISO 8601 (RFC 3339)."""
    expired_at: str
    """Timestamp when the ticket expires. Format: ISO 8601 (RFC 3339)."""
    is_active: bool
    """Whether the ticket is currently active in the matchmaking queue."""
    party_session_id: str
    """Unique identifier for the party session associated with this ticket."""
    proposed_proposal: MatchmakerProposedProposal
    session_id: str
    """Unique identifier for the game session assigned once the matchmaker finds a match."""
    ticket: MatchmakerTicket
    ticket_id: str
    """Unique identifier for the match ticket."""
    unique_ticket_id: str
    """System-generated globally unique identifier for the ticket, distinct from the user-facing ticket ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MatchmakerMatchTicketRecord":
        return cls(
            created_at=d.get("CreatedAt"),
            expired_at=d.get("ExpiredAt"),
            is_active=d.get("IsActive"),
            party_session_id=d.get("PartySessionID"),
            proposed_proposal=MatchmakerProposedProposal.from_dict(
                d["ProposedProposal"]
            )
            if d.get("ProposedProposal")
            else None,
            session_id=d.get("SessionID"),
            ticket=MatchmakerTicket.from_dict(d["Ticket"]) if d.get("Ticket") else None,
            ticket_id=d.get("TicketID"),
            unique_ticket_id=d.get("UniqueTicketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.expired_at is not None:
            out["ExpiredAt"] = self.expired_at
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.party_session_id is not None:
            out["PartySessionID"] = self.party_session_id
        if self.proposed_proposal is not None:
            out["ProposedProposal"] = self.proposed_proposal.to_dict()
        if self.session_id is not None:
            out["SessionID"] = self.session_id
        if self.ticket is not None:
            out["Ticket"] = self.ticket.to_dict()
        if self.ticket_id is not None:
            out["TicketID"] = self.ticket_id
        if self.unique_ticket_id is not None:
            out["UniqueTicketID"] = self.unique_ticket_id
        return out
