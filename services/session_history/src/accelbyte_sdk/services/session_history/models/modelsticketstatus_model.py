# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsticket_model import ModelsTicket


@dataclass(kw_only=True)
class ModelsTicketStatus:
    matched: bool
    ticket: ModelsTicket

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTicketStatus":
        return cls(
            matched=d.get("matched"),
            ticket=ModelsTicket.from_dict(d["ticket"]) if d.get("ticket") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.matched is not None:
            out["matched"] = self.matched
        if self.ticket is not None:
            out["ticket"] = self.ticket.to_dict()
        return out
