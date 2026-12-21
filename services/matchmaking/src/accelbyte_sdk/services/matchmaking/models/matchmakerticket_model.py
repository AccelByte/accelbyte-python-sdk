# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .playerplayerdata_model import PlayerPlayerData
from .matchmakerproposedproposal_model import MatchmakerProposedProposal


@dataclass(kw_only=True)
class MatchmakerTicket:
    """Internal matchmaker representation of a match ticket, containing full state used during the matching process."""

    created_at: str
    """Timestamp of ticket creation. Format: ISO 8601 (RFC 3339)."""
    excluded_sessions: list[str]
    """Session IDs the matchmaker must not place this ticket into."""
    is_active: bool
    """Whether the ticket is currently active in the matchmaking queue."""
    is_pivot: bool
    """Whether this ticket is the pivot ticket driving the current match attempt."""
    is_single_play: bool
    """Whether this ticket is for a single-play session that does not allow rejoining."""
    latencies: dict[str, int]
    """Map of region names to the player's measured latency in milliseconds for each region."""
    match_pool: str
    """Name of the match pool where this ticket queues."""
    matched_at: str
    """Timestamp of match completion. Format: ISO 8601 (RFC 3339)."""
    namespace: str
    """Namespace the ticket belongs to."""
    party_session_id: str
    """Unique identifier for the party session associated with this ticket."""
    players: list[PlayerPlayerData]
    """Players included in this ticket, each with their individual matchmaking attributes."""
    proposed_proposal: MatchmakerProposedProposal
    ticket_attributes: dict[str, Any]
    """Arbitrary key-value attributes attached to the ticket for matchmaking rule evaluation."""
    ticket_id: str
    """Unique identifier for the match ticket."""
    ticket_information: dict[str, Any]
    """Supplemental metadata about the ticket used internally by the matchmaker."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MatchmakerTicket":
        return cls(
            created_at=d.get("CreatedAt"),
            excluded_sessions=d.get("ExcludedSessions", []),
            is_active=d.get("IsActive"),
            is_pivot=d.get("IsPivot"),
            is_single_play=d.get("IsSinglePlay"),
            latencies=d.get("Latencies"),
            match_pool=d.get("MatchPool"),
            matched_at=d.get("MatchedAt"),
            namespace=d.get("Namespace"),
            party_session_id=d.get("PartySessionID"),
            players=[PlayerPlayerData.from_dict(x) for x in d.get("Players") or []],
            proposed_proposal=MatchmakerProposedProposal.from_dict(
                d["ProposedProposal"]
            )
            if d.get("ProposedProposal")
            else None,
            ticket_attributes=d.get("TicketAttributes"),
            ticket_id=d.get("TicketID"),
            ticket_information=d.get("TicketInformation"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.excluded_sessions is not None:
            out["ExcludedSessions"] = self.excluded_sessions
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.is_pivot is not None:
            out["IsPivot"] = self.is_pivot
        if self.is_single_play is not None:
            out["IsSinglePlay"] = self.is_single_play
        if self.latencies is not None:
            out["Latencies"] = self.latencies
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.matched_at is not None:
            out["MatchedAt"] = self.matched_at
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.party_session_id is not None:
            out["PartySessionID"] = self.party_session_id
        if self.players is not None:
            out["Players"] = [x.to_dict() for x in self.players]
        if self.proposed_proposal is not None:
            out["ProposedProposal"] = self.proposed_proposal.to_dict()
        if self.ticket_attributes is not None:
            out["TicketAttributes"] = self.ticket_attributes
        if self.ticket_id is not None:
            out["TicketID"] = self.ticket_id
        if self.ticket_information is not None:
            out["TicketInformation"] = self.ticket_information
        return out
