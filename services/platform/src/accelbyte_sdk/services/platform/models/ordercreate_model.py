# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderCreate:
    """Request to create a store order for a single item, including pricing, locale, and payment options."""

    currency_code: str
    """Currency code, should match currency code in item region data"""
    discount_codes: list[str] | None = None
    """List of discount codes to apply. Between 1 and 10 codes. The system automatically merges duplicate codes."""
    discounted_price: int
    """Discounted price of order, this should match (item_discounted_price * quantity) ifitem discounted price is available, otherwise it should equal to (item_price * quantity) if item is not flexible bundle, if item is flexible bundle, item discounted price should equal estimate discounted price."""
    ext: dict[str, Any] | None = None
    """Extra field to store external order information"""
    item_id: str
    """Unique identifier for the item to purchase."""
    language: str | None = None
    """BCP 47 language tag for the order locale, e.g. en, en-US. Follows RFC5646 and IETF conventions."""
    price: int | None = None
    """Price of order, should match (item_price * quantity) if item is not flexible bundle, should use flexible estimate price if item is flexible bundle"""
    quantity: int
    """Quantity of item, min is 1, and will default use 1 and ignore this quantity field if item is flexible bundle"""
    region: str | None = None
    """Country value from ISO countries"""
    return_url: str | None = None
    """URL to redirect the user to after real-money payment completes."""
    section_id: str | None = None
    """Section Id, required if order consists of section item"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderCreate":
        return cls(
            currency_code=d.get("currencyCode"),
            discount_codes=d.get("discountCodes", []),
            discounted_price=d.get("discountedPrice"),
            ext=d.get("ext"),
            item_id=d.get("itemId"),
            language=d.get("language"),
            price=d.get("price"),
            quantity=d.get("quantity"),
            region=d.get("region"),
            return_url=d.get("returnUrl"),
            section_id=d.get("sectionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.discount_codes is not None:
            out["discountCodes"] = self.discount_codes
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.ext is not None:
            out["ext"] = self.ext
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.language is not None:
            out["language"] = self.language
        if self.price is not None:
            out["price"] = self.price
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.region is not None:
            out["region"] = self.region
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.section_id is not None:
            out["sectionId"] = self.section_id
        return out
