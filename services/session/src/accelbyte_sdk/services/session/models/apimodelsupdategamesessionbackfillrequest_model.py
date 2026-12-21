# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdateGameSessionBackfillRequest:
    """Request to update the backfill ticket ID for a game session."""

    backfill_ticket_id: str
    """New matchmaking backfill ticket ID to associate with the game session."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsUpdateGameSessionBackfillRequest":
        return cls(
            backfill_ticket_id=d.get("backfillTicketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_ticket_id is not None:
            out["backfillTicketID"] = self.backfill_ticket_id
        return out
