# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimatch_model import APIMatch


@dataclass(kw_only=True)
class APIBackfillGetResponse:
    """A backfill ticket representing an open slot in an existing game session, awaiting more players."""

    created_at: str | None = None
    """Timestamp of backfill ticket creation. Format: ISO 8601 (RFC 3339)."""
    match_pool: str | None = None
    """Name of the match pool the backfill ticket belongs to."""
    match_session_id: str | None = None
    """Unique identifier of the game session associated with this backfill ticket."""
    partial_match: APIMatch | None = None
    ticket_id: str | None = None
    """Unique identifier of the backfill ticket."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIBackfillGetResponse":
        return cls(
            created_at=d.get("createdAt"),
            match_pool=d.get("matchPool"),
            match_session_id=d.get("matchSessionID"),
            partial_match=APIMatch.from_dict(d["partialMatch"])
            if d.get("partialMatch")
            else None,
            ticket_id=d.get("ticketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.match_session_id is not None:
            out["matchSessionID"] = self.match_session_id
        if self.partial_match is not None:
            out["partialMatch"] = self.partial_match.to_dict()
        if self.ticket_id is not None:
            out["ticketID"] = self.ticket_id
        return out
