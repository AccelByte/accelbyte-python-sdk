# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiplayerdata_model import APIPlayerData


@dataclass(kw_only=True)
class APITicket:
    """A matchmaking ticket representing a player or party's request to join a game session through matchmaking."""

    created_at: str | None = None
    """Timestamp of ticket creation. Format: ISO 8601 (RFC 3339)."""
    latencies: dict[str, int] | None = None
    """Map of region names to the player's measured latency in milliseconds for each region."""
    match_pool: str | None = None
    """Name of the match pool where this ticket queues."""
    namespace: str | None = None
    """Namespace the ticket belongs to."""
    party_session_id: str | None = None
    """Unique identifier for the party session associated with this ticket."""
    players: list[APIPlayerData] | None = None
    """Players included in this ticket, each with their individual matchmaking attributes."""
    ticket_attributes: dict[str, Any] | None = None
    """Arbitrary key-value attributes attached to the ticket for matchmaking rule evaluation."""
    ticket_id: str | None = None
    """Unique identifier for the match ticket."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APITicket":
        return cls(
            created_at=d.get("createdAt"),
            latencies=d.get("latencies"),
            match_pool=d.get("matchPool"),
            namespace=d.get("namespace"),
            party_session_id=d.get("partySessionID"),
            players=[APIPlayerData.from_dict(x) for x in d.get("players") or []],
            ticket_attributes=d.get("ticketAttributes"),
            ticket_id=d.get("ticketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.latencies is not None:
            out["latencies"] = self.latencies
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.party_session_id is not None:
            out["partySessionID"] = self.party_session_id
        if self.players is not None:
            out["players"] = [x.to_dict() for x in self.players]
        if self.ticket_attributes is not None:
            out["ticketAttributes"] = self.ticket_attributes
        if self.ticket_id is not None:
            out["ticketID"] = self.ticket_id
        return out
