# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsalliancerule_model import ModelsAllianceRule
from .modelsmatchingrule_model import ModelsMatchingRule


@dataclass(kw_only=True)
class ApimodelsXRayTicketObservabilityRequest:
    """Matchmaking observability record for a single ticket, capturing state at a specific point in the matchmaking process."""

    action: str
    """Matchmaking result at the time of this record. Valid values: `matchFound`, `matchNotFound`, `flexed`."""
    active_alliance_rule: ModelsAllianceRule | None = None
    active_matching_rule: list[ModelsMatchingRule] | None = None
    """List of matching rules that were active during this matchmaking tick."""
    function: str | None = None
    """Name of the matchmaking function that generated this record."""
    game_mode: str
    """Name of the match pool this ticket targets."""
    is_backfill_match: bool
    """Whether matchmaking processes this ticket as a backfill rather than a new match."""
    is_rule_set_flexed: bool
    """Whether matchmaking flexed the rule set during this tick."""
    iteration: int | None = None
    """Total matchmaking iterations run before finding a match."""
    match_id: str | None = None
    """Unique identifier of the match created for this ticket. Populated only when the action is `matchFound`."""
    namespace: str
    """Namespace the ticket belongs to."""
    remaining_players_per_ticket: list[int] | None = None
    """Number of remaining players per ticket when matchmaking fails to find a match."""
    remaining_tickets: int | None = None
    """Number of remaining tickets in the pool when matchmaking fails to find a match."""
    session_tick_id: str
    """Unique identifier for the matchmaking session tick, used to distinguish concurrent matching sessions."""
    tick_id: int
    """Sequential tick counter identifying the matchmaking tick this record belongs to."""
    ticket_id: str
    """Unique identifier of the matchmaking ticket."""
    time_to_match_sec: float | None = None
    """Time elapsed in seconds from ticket creation to match found. Populated only when the action is `matchFound`."""
    timestamp: str
    """Submission timestamp for this observability record. Format: ISO 8601 (RFC 3339)."""
    unbackfill_reason: str | None = None
    """Reason why the backfill attempt could not complete."""
    unmatch_reason: str | None = None
    """Reason why matchmaking failed to find a match for this ticket."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsXRayTicketObservabilityRequest":
        return cls(
            action=d.get("action"),
            active_alliance_rule=ModelsAllianceRule.from_dict(d["activeAllianceRule"])
            if d.get("activeAllianceRule")
            else None,
            active_matching_rule=[
                ModelsMatchingRule.from_dict(x)
                for x in d.get("activeMatchingRule") or []
            ],
            function=d.get("function"),
            game_mode=d.get("gameMode"),
            is_backfill_match=d.get("isBackfillMatch"),
            is_rule_set_flexed=d.get("isRuleSetFlexed"),
            iteration=d.get("iteration"),
            match_id=d.get("matchID"),
            namespace=d.get("namespace"),
            remaining_players_per_ticket=d.get("remainingPlayersPerTicket", []),
            remaining_tickets=d.get("remainingTickets"),
            session_tick_id=d.get("sessionTickID"),
            tick_id=d.get("tickID"),
            ticket_id=d.get("ticketID"),
            time_to_match_sec=d.get("timeToMatchSec"),
            timestamp=d.get("timestamp"),
            unbackfill_reason=d.get("unbackfillReason"),
            unmatch_reason=d.get("unmatchReason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.active_alliance_rule is not None:
            out["activeAllianceRule"] = self.active_alliance_rule.to_dict()
        if self.active_matching_rule is not None:
            out["activeMatchingRule"] = [x.to_dict() for x in self.active_matching_rule]
        if self.function is not None:
            out["function"] = self.function
        if self.game_mode is not None:
            out["gameMode"] = self.game_mode
        if self.is_backfill_match is not None:
            out["isBackfillMatch"] = self.is_backfill_match
        if self.is_rule_set_flexed is not None:
            out["isRuleSetFlexed"] = self.is_rule_set_flexed
        if self.iteration is not None:
            out["iteration"] = self.iteration
        if self.match_id is not None:
            out["matchID"] = self.match_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.remaining_players_per_ticket is not None:
            out["remainingPlayersPerTicket"] = self.remaining_players_per_ticket
        if self.remaining_tickets is not None:
            out["remainingTickets"] = self.remaining_tickets
        if self.session_tick_id is not None:
            out["sessionTickID"] = self.session_tick_id
        if self.tick_id is not None:
            out["tickID"] = self.tick_id
        if self.ticket_id is not None:
            out["ticketID"] = self.ticket_id
        if self.time_to_match_sec is not None:
            out["timeToMatchSec"] = self.time_to_match_sec
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        if self.unbackfill_reason is not None:
            out["unbackfillReason"] = self.unbackfill_reason
        if self.unmatch_reason is not None:
            out["unmatchReason"] = self.unmatch_reason
        return out
