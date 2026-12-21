# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsplayerdata_model import ModelsPlayerData
from .modelsproposedproposal_model import ModelsProposedProposal


@dataclass(kw_only=True)
class ApimodelsXRayTicketMatchesResult:
    actual_time_to_match: str | None = None
    created_at: str | None = None
    is_pivot: bool | None = None
    latencies: dict[str, int] | None = None
    match_pool: str | None = None
    matched_at: str | None = None
    namespace: str | None = None
    party_session_id: str | None = None
    players: list[ModelsPlayerData] | None = None
    proposed_proposal: ModelsProposedProposal | None = None
    region_preference: list[str] | None = None
    ticket_attributes: dict[str, Any] | None = None
    ticket_id: str | None = None
    time_to_match: float | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsXRayTicketMatchesResult":
        return cls(
            actual_time_to_match=d.get("ActualTimeToMatch"),
            created_at=d.get("CreatedAt"),
            is_pivot=d.get("IsPivot"),
            latencies=d.get("Latencies"),
            match_pool=d.get("MatchPool"),
            matched_at=d.get("MatchedAt"),
            namespace=d.get("Namespace"),
            party_session_id=d.get("PartySessionID"),
            players=[ModelsPlayerData.from_dict(x) for x in d.get("Players") or []],
            proposed_proposal=ModelsProposedProposal.from_dict(d["ProposedProposal"])
            if d.get("ProposedProposal")
            else None,
            region_preference=d.get("RegionPreference", []),
            ticket_attributes=d.get("TicketAttributes"),
            ticket_id=d.get("TicketID"),
            time_to_match=d.get("TimeToMatch"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.actual_time_to_match is not None:
            out["ActualTimeToMatch"] = self.actual_time_to_match
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.is_pivot is not None:
            out["IsPivot"] = self.is_pivot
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
        if self.region_preference is not None:
            out["RegionPreference"] = self.region_preference
        if self.ticket_attributes is not None:
            out["TicketAttributes"] = self.ticket_attributes
        if self.ticket_id is not None:
            out["TicketID"] = self.ticket_id
        if self.time_to_match is not None:
            out["TimeToMatch"] = self.time_to_match
        return out
