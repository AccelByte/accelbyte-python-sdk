# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiteam_model import APITeam
from .apiticket_model import APITicket


@dataclass(kw_only=True)
class APIMatch:
    """A completed or in-progress match, including teams, tickets, and server information."""

    backfill: bool | None = None
    """Whether backfill created this match."""
    client_version: str | None = None
    """Client version required for this match."""
    match_attributes: dict[str, Any] | None = None
    """Arbitrary attributes associated with this match, used by the match function."""
    region_preference: list[str] | None = None
    """Ordered list of preferred regions for the match server."""
    server_name: str | None = None
    """Name of the dedicated server assigned to this match."""
    teams: list[APITeam] | None = None
    """Teams assigned in this match."""
    tickets: list[APITicket] | None = None
    """Matchmaking tickets included in this match."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatch":
        return cls(
            backfill=d.get("backfill"),
            client_version=d.get("clientVersion"),
            match_attributes=d.get("matchAttributes"),
            region_preference=d.get("regionPreference", []),
            server_name=d.get("serverName"),
            teams=[APITeam.from_dict(x) for x in d.get("teams") or []],
            tickets=[APITicket.from_dict(x) for x in d.get("tickets") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill is not None:
            out["backfill"] = self.backfill
        if self.client_version is not None:
            out["clientVersion"] = self.client_version
        if self.match_attributes is not None:
            out["matchAttributes"] = self.match_attributes
        if self.region_preference is not None:
            out["regionPreference"] = self.region_preference
        if self.server_name is not None:
            out["serverName"] = self.server_name
        if self.teams is not None:
            out["teams"] = [x.to_dict() for x in self.teams]
        if self.tickets is not None:
            out["tickets"] = [x.to_dict() for x in self.tickets]
        return out
