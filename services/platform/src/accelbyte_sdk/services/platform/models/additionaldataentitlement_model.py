# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .clienttransaction_model import ClientTransaction


@dataclass(kw_only=True)
class AdditionalDataEntitlement:
    """Additional data attached to an entitlement transaction."""

    client_transaction: list[ClientTransaction] | None = None
    """Client-provided transaction reference for this entitlement."""
    entitlement_id: str | None = None
    """Unique identifier for the associated entitlement."""
    usage_count: int | None = None
    """Number of uses consumed from this entitlement."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AdditionalDataEntitlement":
        return cls(
            client_transaction=[
                ClientTransaction.from_dict(x) for x in d.get("clientTransaction") or []
            ],
            entitlement_id=d.get("entitlementId"),
            usage_count=d.get("usageCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_transaction is not None:
            out["clientTransaction"] = [x.to_dict() for x in self.client_transaction]
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.usage_count is not None:
            out["usageCount"] = self.usage_count
        return out
