# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsbackfillproposal_model import ModelsBackfillProposal
from .modelsbackfillticket_model import ModelsBackfillTicket
from .modelsticket_model import ModelsTicket


@dataclass(kw_only=True)
class ApimodelsMatchmakingHistory:
    backfill_proposal: ModelsBackfillProposal | None = None
    backfill_ticket: ModelsBackfillTicket | None = None
    event_name: str | None = None
    requested_user_id: str | None = None
    ticket: ModelsTicket | None = None
    timestamp: str | None = None
    unbackfill_reason: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsMatchmakingHistory":
        return cls(
            backfill_proposal=ModelsBackfillProposal.from_dict(d["backfillProposal"])
            if d.get("backfillProposal")
            else None,
            backfill_ticket=ModelsBackfillTicket.from_dict(d["backfillTicket"])
            if d.get("backfillTicket")
            else None,
            event_name=d.get("eventName"),
            requested_user_id=d.get("requestedUserID"),
            ticket=ModelsTicket.from_dict(d["ticket"]) if d.get("ticket") else None,
            timestamp=d.get("timestamp"),
            unbackfill_reason=d.get("unbackfillReason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_proposal is not None:
            out["backfillProposal"] = self.backfill_proposal.to_dict()
        if self.backfill_ticket is not None:
            out["backfillTicket"] = self.backfill_ticket.to_dict()
        if self.event_name is not None:
            out["eventName"] = self.event_name
        if self.requested_user_id is not None:
            out["requestedUserID"] = self.requested_user_id
        if self.ticket is not None:
            out["ticket"] = self.ticket.to_dict()
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        if self.unbackfill_reason is not None:
            out["unbackfillReason"] = self.unbackfill_reason
        return out
