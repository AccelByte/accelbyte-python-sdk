# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsxrayticketobservabilityrequest_model import (
    ApimodelsXRayTicketObservabilityRequest,
)


@dataclass(kw_only=True)
class ApimodelsXRayBulkTicketObservabilityRequest:
    """Bulk request for submitting matchmaking observability records for a batch of tickets in a single call."""

    ticket_observabilities: list[ApimodelsXRayTicketObservabilityRequest]
    """List of individual ticket observability records to submit."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsXRayBulkTicketObservabilityRequest":
        return cls(
            ticket_observabilities=[
                ApimodelsXRayTicketObservabilityRequest.from_dict(x)
                for x in d.get("ticketObservabilities") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ticket_observabilities is not None:
            out["ticketObservabilities"] = [
                x.to_dict() for x in self.ticket_observabilities
            ]
        return out
