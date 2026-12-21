# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsXRayBulkTicketObservabilityResponse:
    """Response returned after submitting a bulk ticket observability request, containing the IDs of the created records."""

    ticket_i_ds: list[str]
    """Ticket IDs of the observability records the server created."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsXRayBulkTicketObservabilityResponse":
        return cls(
            ticket_i_ds=d.get("ticketIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ticket_i_ds is not None:
            out["ticketIDs"] = self.ticket_i_ds
        return out
