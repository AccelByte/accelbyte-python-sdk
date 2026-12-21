# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelseventmatchhistory_model import ApimodelsEventMatchHistory
from .modelsticket_model import ModelsTicket


@dataclass(kw_only=True)
class ApimodelsXRayMatchTicketHistory:
    action: str
    match: ApimodelsEventMatchHistory | None = None
    ticket: ModelsTicket | None = None
    timestamp: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsXRayMatchTicketHistory":
        return cls(
            action=d.get("action"),
            match=ApimodelsEventMatchHistory.from_dict(d["match"])
            if d.get("match")
            else None,
            ticket=ModelsTicket.from_dict(d["ticket"]) if d.get("ticket") else None,
            timestamp=d.get("timestamp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.match is not None:
            out["match"] = self.match.to_dict()
        if self.ticket is not None:
            out["ticket"] = self.ticket.to_dict()
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        return out
