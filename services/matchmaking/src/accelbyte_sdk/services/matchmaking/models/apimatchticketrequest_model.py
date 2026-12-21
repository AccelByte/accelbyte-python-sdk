# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIMatchTicketRequest:
    """Request body for creating a matchmaking ticket."""

    attributes: dict[str, Any]
    """Custom attributes for the matchmaking ticket, passed to the match function."""
    excluded_sessions: list[str] | None = None
    """List of game session IDs to exclude from match results, such as sessions the player recently left."""
    latencies: dict[str, int]
    """Map of region name to player latency in milliseconds, used for region selection."""
    match_pool: str
    """Name of the match pool to submit this ticket to."""
    session_id: str | None = None
    """Unique identifier of the game session associated with this ticket."""
    storage: dict[str, Any] | None = None
    """Leader session storage"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatchTicketRequest":
        return cls(
            attributes=d.get("attributes"),
            excluded_sessions=d.get("excludedSessions", []),
            latencies=d.get("latencies"),
            match_pool=d.get("matchPool"),
            session_id=d.get("sessionID"),
            storage=d.get("storage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.excluded_sessions is not None:
            out["excludedSessions"] = self.excluded_sessions
        if self.latencies is not None:
            out["latencies"] = self.latencies
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.session_id is not None:
            out["sessionID"] = self.session_id
        if self.storage is not None:
            out["storage"] = self.storage
        return out
