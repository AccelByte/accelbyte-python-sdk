# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .discountcategory_model import DiscountCategory
from .discountitem_model import DiscountItem


@dataclass(kw_only=True)
class DiscountConfig:
    """Configuration for a discount, including type, amount, applicable items, and stackability."""

    categories: list[DiscountCategory] | None = None
    """Applicable category paths. The service ignores this when restrictType is NONE."""
    currency_code: str | None = None
    """Currency code for the discount amount."""
    currency_namespace: str | None = None
    """Namespace of the currency used for the discount amount."""
    discount_amount: int | None = None
    """Discount percentage"""
    discount_percentage: int | None = None
    """Discount percentage to apply, as a whole number."""
    discount_type: str | None = None
    """Type of discount to apply. Valid values: AMOUNT, PERCENTAGE."""
    items: list[DiscountItem] | None = None
    """Applicable items. The service ignores this when restrictType is NONE."""
    restrict_type: str | None = None
    """Restrict type, default is no restrict"""
    stackable: bool | None = None
    """Whether users can combine this discount with other discount codes. Defaults to false."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DiscountConfig":
        return cls(
            categories=[
                DiscountCategory.from_dict(x) for x in d.get("categories") or []
            ],
            currency_code=d.get("currencyCode"),
            currency_namespace=d.get("currencyNamespace"),
            discount_amount=d.get("discountAmount"),
            discount_percentage=d.get("discountPercentage"),
            discount_type=d.get("discountType"),
            items=[DiscountItem.from_dict(x) for x in d.get("items") or []],
            restrict_type=d.get("restrictType"),
            stackable=d.get("stackable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.categories is not None:
            out["categories"] = [x.to_dict() for x in self.categories]
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_namespace is not None:
            out["currencyNamespace"] = self.currency_namespace
        if self.discount_amount is not None:
            out["discountAmount"] = self.discount_amount
        if self.discount_percentage is not None:
            out["discountPercentage"] = self.discount_percentage
        if self.discount_type is not None:
            out["discountType"] = self.discount_type
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.restrict_type is not None:
            out["restrictType"] = self.restrict_type
        if self.stackable is not None:
            out["stackable"] = self.stackable
        return out
