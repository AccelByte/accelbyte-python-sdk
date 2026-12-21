# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsXRayTicketObservabilityResponse:
    """Response returned after submitting a single ticket observability record."""

    ticket_id: str
    """Unique identifier for the newly created ticket observability record."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsXRayTicketObservabilityResponse":
        return cls(
            ticket_id=d.get("ticketID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ticket_id is not None:
            out["ticketID"] = self.ticket_id
        return out
