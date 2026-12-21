# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulfillmentv2result_model import FulfillmentV2Result
from .revokefulfillmentv2result_model import RevokeFulfillmentV2Result


@dataclass(kw_only=True)
class IAPOrderLineItemInfo:
    """Individual line item within an IAP order, including fulfillment state, platform, and third-party identifiers."""

    amount: int | None = None
    """The total cost of the item to the user excluding VAT (in cents)."""
    iap_order_no: str | None = None
    """The AGS IAP order number."""
    id_: str | None = None
    """The unique identifier for the order."""
    item_identity: str | None = None
    """The AGS item identifier for the order."""
    item_identity_type: str | None = None
    """The type of item identity used to identify this line item (e.g. SKU, product ID)."""
    last_fulfillment_v2_result: FulfillmentV2Result | None = None
    """The outcome of the most recent fulfillment attempt."""
    last_revoke_fulfillment_v2_result: RevokeFulfillmentV2Result | None = None
    """The outcome of the most recent fulfillment revocation attempt."""
    line_item_id: str | None = None
    """The unique identifier for the item within the order, for steam, it's array index"""
    namespace: str | None = None
    """The namespace representing the AGS namespace."""
    platform: str | None = None
    """The platform on which the user placed the order."""
    qty: int | None = None
    """The quantity of the item ordered."""
    sandbox: bool | None = None
    """Whether the user placed this order in a sandbox (test) environment."""
    status: str | None = None
    """The status of the order."""
    status_reason: str | None = None
    """A reason or explanation for the current status of the order."""
    third_party_item_id: str | None = None
    """The third-party item identifier related to the order."""
    third_party_order_id: str | None = None
    """The third-party order identifier for this IAP transaction."""
    user_id: str | None = None
    """The unique identifier of the AGS user."""
    vat: int | None = None
    """The VAT or tax amount (in cents)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IAPOrderLineItemInfo":
        return cls(
            amount=d.get("amount"),
            iap_order_no=d.get("iapOrderNo"),
            id_=d.get("id"),
            item_identity=d.get("itemIdentity"),
            item_identity_type=d.get("itemIdentityType"),
            last_fulfillment_v2_result=FulfillmentV2Result.from_dict(
                d["lastFulfillmentV2Result"]
            )
            if d.get("lastFulfillmentV2Result")
            else None,
            last_revoke_fulfillment_v2_result=RevokeFulfillmentV2Result.from_dict(
                d["lastRevokeFulfillmentV2Result"]
            )
            if d.get("lastRevokeFulfillmentV2Result")
            else None,
            line_item_id=d.get("lineItemId"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            qty=d.get("qty"),
            sandbox=d.get("sandbox"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            third_party_item_id=d.get("thirdPartyItemId"),
            third_party_order_id=d.get("thirdPartyOrderId"),
            user_id=d.get("userId"),
            vat=d.get("vat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.iap_order_no is not None:
            out["iapOrderNo"] = self.iap_order_no
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_identity is not None:
            out["itemIdentity"] = self.item_identity
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        if self.last_fulfillment_v2_result is not None:
            out["lastFulfillmentV2Result"] = self.last_fulfillment_v2_result.to_dict()
        if self.last_revoke_fulfillment_v2_result is not None:
            out[
                "lastRevokeFulfillmentV2Result"
            ] = self.last_revoke_fulfillment_v2_result.to_dict()
        if self.line_item_id is not None:
            out["lineItemId"] = self.line_item_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.qty is not None:
            out["qty"] = self.qty
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.third_party_item_id is not None:
            out["thirdPartyItemId"] = self.third_party_item_id
        if self.third_party_order_id is not None:
            out["thirdPartyOrderId"] = self.third_party_order_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.vat is not None:
            out["vat"] = self.vat
        return out
