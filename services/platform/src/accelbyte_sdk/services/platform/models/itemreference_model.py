# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemReference:
    """Reference linking an entitlement or revocation record back to the store item and fulfillment source."""

    code_redemption_id: str | None = None
    """Unique identifier for the code redemption that granted this item."""
    condition_name: str | None = None
    """Name of the fulfillment condition associated with this reference."""
    dlc_id: str | None = None
    """Unique identifier for the DLC associated with this item reference."""
    item_id: str | None = None
    """Unique identifier for the store item."""
    namespace: str | None = None
    """Game namespace."""
    platform: str | None = None
    """Third-party platform associated with this item reference."""
    platform_product_id: str | None = None
    """Product identifier on the third-party platform for this item."""
    reference_id: str | None = None
    """Unique identifier for this reference record."""
    reward_code: str | None = None
    """Reward code the user redeemed to receive this item."""
    store_id: str | None = None
    """Unique identifier for the store this item belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemReference":
        return cls(
            code_redemption_id=d.get("codeRedemptionId"),
            condition_name=d.get("conditionName"),
            dlc_id=d.get("dlcId"),
            item_id=d.get("itemId"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            platform_product_id=d.get("platformProductId"),
            reference_id=d.get("referenceId"),
            reward_code=d.get("rewardCode"),
            store_id=d.get("storeId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code_redemption_id is not None:
            out["codeRedemptionId"] = self.code_redemption_id
        if self.condition_name is not None:
            out["conditionName"] = self.condition_name
        if self.dlc_id is not None:
            out["dlcId"] = self.dlc_id
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.platform_product_id is not None:
            out["platformProductId"] = self.platform_product_id
        if self.reference_id is not None:
            out["referenceId"] = self.reference_id
        if self.reward_code is not None:
            out["rewardCode"] = self.reward_code
        if self.store_id is not None:
            out["storeId"] = self.store_id
        return out
