# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiproposedproposal_model import APIProposedProposal


@dataclass(kw_only=True)
class APIMatchTicketStatus:
    """Current status of a match ticket, including match pool assignment, match result, and session details."""

    is_active: bool | None = None
    """Whether the match ticket is currently active in the matchmaking queue."""
    match_found: bool
    """Whether the matchmaker has found a match for this ticket."""
    match_pool: str | None = None
    """Name of the match pool where this ticket queues."""
    match_ticket_id: str | None = None
    """Unique identifier for the match ticket."""
    proposed_proposal: APIProposedProposal | None = None
    """The proposed match returned once the matchmaker finds a match."""
    session_id: str
    """Unique identifier for the session associated with the matched proposal."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatchTicketStatus":
        return cls(
            is_active=d.get("isActive"),
            match_found=d.get("matchFound"),
            match_pool=d.get("matchPool"),
            match_ticket_id=d.get("matchTicketID"),
            proposed_proposal=APIProposedProposal.from_dict(d["proposedProposal"])
            if d.get("proposedProposal")
            else None,
            session_id=d.get("sessionID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.match_found is not None:
            out["matchFound"] = self.match_found
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.match_ticket_id is not None:
            out["matchTicketID"] = self.match_ticket_id
        if self.proposed_proposal is not None:
            out["proposedProposal"] = self.proposed_proposal.to_dict()
        if self.session_id is not None:
            out["sessionID"] = self.session_id
        return out
