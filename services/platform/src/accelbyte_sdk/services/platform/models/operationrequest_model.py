# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditpayload_model import CreditPayload
from .debitpayload_model import DebitPayload
from .fulfillitempayload_model import FulFillItemPayload
from .revokeentitlementpayload_model import RevokeEntitlementPayload


@dataclass(kw_only=True)
class OperationRequest:
    """Represents a single operation request."""

    credit_payload: CreditPayload | None = None
    debit_payload: DebitPayload | None = None
    ful_fill_item_payload: FulFillItemPayload | None = None
    revoke_entitlement_payload: RevokeEntitlementPayload | None = None
    type_: str | None = None
    """Type of asynchronous operation to perform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OperationRequest":
        return cls(
            credit_payload=CreditPayload.from_dict(d["creditPayload"])
            if d.get("creditPayload")
            else None,
            debit_payload=DebitPayload.from_dict(d["debitPayload"])
            if d.get("debitPayload")
            else None,
            ful_fill_item_payload=FulFillItemPayload.from_dict(d["fulFillItemPayload"])
            if d.get("fulFillItemPayload")
            else None,
            revoke_entitlement_payload=RevokeEntitlementPayload.from_dict(
                d["revokeEntitlementPayload"]
            )
            if d.get("revokeEntitlementPayload")
            else None,
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_payload is not None:
            out["creditPayload"] = self.credit_payload.to_dict()
        if self.debit_payload is not None:
            out["debitPayload"] = self.debit_payload.to_dict()
        if self.ful_fill_item_payload is not None:
            out["fulFillItemPayload"] = self.ful_fill_item_payload.to_dict()
        if self.revoke_entitlement_payload is not None:
            out["revokeEntitlementPayload"] = self.revoke_entitlement_payload.to_dict()
        if self.type_ is not None:
            out["type"] = self.type_
        return out
