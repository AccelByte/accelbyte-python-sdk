# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsalliancerule_model import ModelsAllianceRule
from .modelsmatchingrule_model import ModelsMatchingRule
from .modelsmatchmakingresult_model import ModelsMatchmakingResult


@dataclass(kw_only=True)
class ModelsTicketData:
    action: str
    active_alliance_rule: ModelsAllianceRule | None = None
    active_matching_rule: list[ModelsMatchingRule] | None = None
    elapsed_time: float | None = None
    function: str | None = None
    game_mode: str
    is_backfill_match: bool
    is_pivot: bool
    is_rule_set_flexed: bool
    iteration: int | None = None
    match_id: str | None = None
    matched_region: str
    member_attributes: dict[str, Any]
    namespace: str
    party_id: str
    pod_name: str
    remaining_players_per_ticket: list[int] | None = None
    remaining_tickets: int | None = None
    session: ModelsMatchmakingResult | None = None
    session_tick_id: str
    tick_id: int
    time_to_match_sec: float | None = None
    timestamp: str
    total_players: int
    unbackfill_reason: str | None = None
    unmatch_reason: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTicketData":
        return cls(
            action=d.get("action"),
            active_alliance_rule=ModelsAllianceRule.from_dict(d["activeAllianceRule"])
            if d.get("activeAllianceRule")
            else None,
            active_matching_rule=[
                ModelsMatchingRule.from_dict(x)
                for x in d.get("activeMatchingRule") or []
            ],
            elapsed_time=d.get("elapsedTime"),
            function=d.get("function"),
            game_mode=d.get("gameMode"),
            is_backfill_match=d.get("isBackfillMatch"),
            is_pivot=d.get("isPivot"),
            is_rule_set_flexed=d.get("isRuleSetFlexed"),
            iteration=d.get("iteration"),
            match_id=d.get("matchID"),
            matched_region=d.get("matchedRegion"),
            member_attributes=d.get("memberAttributes"),
            namespace=d.get("namespace"),
            party_id=d.get("partyID"),
            pod_name=d.get("podName"),
            remaining_players_per_ticket=d.get("remainingPlayersPerTicket", []),
            remaining_tickets=d.get("remainingTickets"),
            session=ModelsMatchmakingResult.from_dict(d["session"])
            if d.get("session")
            else None,
            session_tick_id=d.get("sessionTickID"),
            tick_id=d.get("tickID"),
            time_to_match_sec=d.get("timeToMatchSec"),
            timestamp=d.get("timestamp"),
            total_players=d.get("totalPlayers"),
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
        if self.elapsed_time is not None:
            out["elapsedTime"] = self.elapsed_time
        if self.function is not None:
            out["function"] = self.function
        if self.game_mode is not None:
            out["gameMode"] = self.game_mode
        if self.is_backfill_match is not None:
            out["isBackfillMatch"] = self.is_backfill_match
        if self.is_pivot is not None:
            out["isPivot"] = self.is_pivot
        if self.is_rule_set_flexed is not None:
            out["isRuleSetFlexed"] = self.is_rule_set_flexed
        if self.iteration is not None:
            out["iteration"] = self.iteration
        if self.match_id is not None:
            out["matchID"] = self.match_id
        if self.matched_region is not None:
            out["matchedRegion"] = self.matched_region
        if self.member_attributes is not None:
            out["memberAttributes"] = self.member_attributes
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.party_id is not None:
            out["partyID"] = self.party_id
        if self.pod_name is not None:
            out["podName"] = self.pod_name
        if self.remaining_players_per_ticket is not None:
            out["remainingPlayersPerTicket"] = self.remaining_players_per_ticket
        if self.remaining_tickets is not None:
            out["remainingTickets"] = self.remaining_tickets
        if self.session is not None:
            out["session"] = self.session.to_dict()
        if self.session_tick_id is not None:
            out["sessionTickID"] = self.session_tick_id
        if self.tick_id is not None:
            out["tickID"] = self.tick_id
        if self.time_to_match_sec is not None:
            out["timeToMatchSec"] = self.time_to_match_sec
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        if self.total_players is not None:
            out["totalPlayers"] = self.total_players
        if self.unbackfill_reason is not None:
            out["unbackfillReason"] = self.unbackfill_reason
        if self.unmatch_reason is not None:
            out["unmatchReason"] = self.unmatch_reason
        return out
