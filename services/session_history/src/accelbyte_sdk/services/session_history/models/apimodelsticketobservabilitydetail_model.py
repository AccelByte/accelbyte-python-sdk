# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsticketobservabilityhistory_model import (
    ApimodelsTicketObservabilityHistory,
)
from .modelsticketobservability_model import ModelsTicketObservability
from .modelsticket_model import ModelsTicket


@dataclass(kw_only=True)
class ApimodelsTicketObservabilityDetail:
    action: str
    created_at: str
    expired_at: str
    game_mode: str
    history: list[ApimodelsTicketObservabilityHistory] | None = None
    last_data: ModelsTicketObservability | None = None
    match_id: str
    namespace: str
    party_id: str
    regions: str
    remaining_players_per_ticket: list[int] | None = None
    remaining_tickets: int
    requested_region: list[str] | None = None
    rule_set: dict[str, Any] | None = None
    ticket: ModelsTicket | None = None
    ticket_id: str
    time_to_match_sec: float | None = None
    updated_at: str
    user_i_ds: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsTicketObservabilityDetail":
        return cls(
            action=d.get("action"),
            created_at=d.get("createdAt"),
            expired_at=d.get("expiredAt"),
            game_mode=d.get("game_mode"),
            history=[
                ApimodelsTicketObservabilityHistory.from_dict(x)
                for x in d.get("history") or []
            ],
            last_data=ModelsTicketObservability.from_dict(d["lastData"])
            if d.get("lastData")
            else None,
            match_id=d.get("matchId"),
            namespace=d.get("namespace"),
            party_id=d.get("party_id"),
            regions=d.get("regions"),
            remaining_players_per_ticket=d.get("remainingPlayersPerTicket", []),
            remaining_tickets=d.get("remainingTickets"),
            requested_region=d.get("requestedRegion", []),
            rule_set=d.get("ruleSet"),
            ticket=ModelsTicket.from_dict(d["ticket"]) if d.get("ticket") else None,
            ticket_id=d.get("ticket_id"),
            time_to_match_sec=d.get("timeToMatchSec"),
            updated_at=d.get("updatedAt"),
            user_i_ds=d.get("userIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.game_mode is not None:
            out["game_mode"] = self.game_mode
        if self.history is not None:
            out["history"] = [x.to_dict() for x in self.history]
        if self.last_data is not None:
            out["lastData"] = self.last_data.to_dict()
        if self.match_id is not None:
            out["matchId"] = self.match_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.party_id is not None:
            out["party_id"] = self.party_id
        if self.regions is not None:
            out["regions"] = self.regions
        if self.remaining_players_per_ticket is not None:
            out["remainingPlayersPerTicket"] = self.remaining_players_per_ticket
        if self.remaining_tickets is not None:
            out["remainingTickets"] = self.remaining_tickets
        if self.requested_region is not None:
            out["requestedRegion"] = self.requested_region
        if self.rule_set is not None:
            out["ruleSet"] = self.rule_set
        if self.ticket is not None:
            out["ticket"] = self.ticket.to_dict()
        if self.ticket_id is not None:
            out["ticket_id"] = self.ticket_id
        if self.time_to_match_sec is not None:
            out["timeToMatchSec"] = self.time_to_match_sec
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_i_ds is not None:
            out["userIDs"] = self.user_i_ds
        return out
