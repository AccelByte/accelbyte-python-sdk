# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditsummary_model import CreditSummary
from .entitlementinfo_model import EntitlementInfo


@dataclass(kw_only=True)
class EntitlementSoldResult:
    """Result of selling a consumable entitlement, including updated entitlement state and credit summaries."""

    credit_summaries: list[CreditSummary] | None = None
    """CreditSummaries, The money from the sale"""
    entitlement_info: EntitlementInfo | None = None
    """Updated entitlement state after the sale."""
    replayed: bool | None = None
    """Whether this response replays a previous successful response. Only present when a requestId was included."""
    request_id: str | None = None
    """Client-provided request ID used for idempotency."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementSoldResult":
        return cls(
            credit_summaries=[
                CreditSummary.from_dict(x) for x in d.get("creditSummaries") or []
            ],
            entitlement_info=EntitlementInfo.from_dict(d["entitlementInfo"])
            if d.get("entitlementInfo")
            else None,
            replayed=d.get("replayed"),
            request_id=d.get("requestId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_summaries is not None:
            out["creditSummaries"] = [x.to_dict() for x in self.credit_summaries]
        if self.entitlement_info is not None:
            out["entitlementInfo"] = self.entitlement_info.to_dict()
        if self.replayed is not None:
            out["replayed"] = self.replayed
        if self.request_id is not None:
            out["requestId"] = self.request_id
        return out
