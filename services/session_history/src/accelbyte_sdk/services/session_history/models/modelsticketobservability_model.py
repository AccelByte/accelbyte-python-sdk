# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsticketdata_model import ModelsTicketData


@dataclass(kw_only=True)
class ModelsTicketObservability:
    ticket: ModelsTicketData

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTicketObservability":
        return cls(
            ticket=ModelsTicketData.from_dict(d["ticket"]) if d.get("ticket") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ticket is not None:
            out["ticket"] = self.ticket.to_dict()
        return out
