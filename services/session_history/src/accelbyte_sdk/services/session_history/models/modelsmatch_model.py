# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsteam_model import ModelsTeam
from .modelsmatchticket_model import ModelsMatchTicket


@dataclass(kw_only=True)
class ModelsMatch:
    backfill: bool | None = None
    client_version: str | None = None
    match_attributes: dict[str, Any] | None = None
    pivot_id: str | None = None
    region_preference: list[str] | None = None
    server_name: str | None = None
    teams: list[ModelsTeam] | None = None
    tickets: list[ModelsMatchTicket] | None = None
    timestamp: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMatch":
        return cls(
            backfill=d.get("Backfill"),
            client_version=d.get("ClientVersion"),
            match_attributes=d.get("MatchAttributes"),
            pivot_id=d.get("PivotID"),
            region_preference=d.get("RegionPreference", []),
            server_name=d.get("ServerName"),
            teams=[ModelsTeam.from_dict(x) for x in d.get("Teams") or []],
            tickets=[ModelsMatchTicket.from_dict(x) for x in d.get("Tickets") or []],
            timestamp=d.get("Timestamp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill is not None:
            out["Backfill"] = self.backfill
        if self.client_version is not None:
            out["ClientVersion"] = self.client_version
        if self.match_attributes is not None:
            out["MatchAttributes"] = self.match_attributes
        if self.pivot_id is not None:
            out["PivotID"] = self.pivot_id
        if self.region_preference is not None:
            out["RegionPreference"] = self.region_preference
        if self.server_name is not None:
            out["ServerName"] = self.server_name
        if self.teams is not None:
            out["Teams"] = [x.to_dict() for x in self.teams]
        if self.tickets is not None:
            out["Tickets"] = [x.to_dict() for x in self.tickets]
        if self.timestamp is not None:
            out["Timestamp"] = self.timestamp
        return out
