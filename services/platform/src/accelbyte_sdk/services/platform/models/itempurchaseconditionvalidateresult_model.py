# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .conditiongroupvalidateresult_model import ConditionGroupValidateResult


@dataclass(kw_only=True)
class ItemPurchaseConditionValidateResult:
    """Validation result for a single item's purchase conditions, indicating whether the user may purchase it."""

    item_id: str | None = None
    """Unique identifier for the validated store item."""
    purchasable: bool | None = None
    """Whether the user meets all purchase conditions for this item."""
    sku: str | None = None
    """Stock-keeping unit identifier for the store item."""
    validate_details: list[ConditionGroupValidateResult] | None = None
    """List of per-condition-group validation results. Each entry corresponds to the purchase condition group at the same index."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemPurchaseConditionValidateResult":
        return cls(
            item_id=d.get("itemId"),
            purchasable=d.get("purchasable"),
            sku=d.get("sku"),
            validate_details=[
                ConditionGroupValidateResult.from_dict(x)
                for x in d.get("validateDetails") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.purchasable is not None:
            out["purchasable"] = self.purchasable
        if self.sku is not None:
            out["sku"] = self.sku
        if self.validate_details is not None:
            out["validateDetails"] = [x.to_dict() for x in self.validate_details]
        return out
