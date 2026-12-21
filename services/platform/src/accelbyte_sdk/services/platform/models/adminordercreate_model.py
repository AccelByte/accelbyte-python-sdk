# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .ordercreationoptions_model import OrderCreationOptions


@dataclass(kw_only=True)
class AdminOrderCreate:
    """Order creation request for administrative use."""

    currency_code: str
    """Currency code, should match currency code in item region data"""
    currency_namespace: str | None = None
    """Namespace for the currency; required when skipPriceValidation is active in options."""
    discount_codes: list[str] | None = None
    """Discount codes to apply to the order; 1 to 10 codes per request."""
    discounted_price: int
    """Discounted price of order, this should match (item_discounted_price * quantity) ifitem discounted price is available, otherwise it should equal to (item_price * quantity) if item is not flexible bundle, if item is flexible bundle, item discounted price should equal estimate discounted price."""
    entitlement_platform: str | None = None
    """Platform the user is playing on, used to grant platform-specific entitlements."""
    ext: dict[str, Any] | None = None
    """Extra field to store external order information"""
    item_id: str
    """Unique identifier for the item to order."""
    language: str | None = None
    """Language tag for localized content (e.g., en, en-US)."""
    options: OrderCreationOptions | None = None
    """Creation options"""
    platform: str | None = None
    """Platform the user is playing on, used to process payment."""
    price: int | None = None
    """Price of order, should match (item_price * quantity) if item is not flexible bundle, should use flexible estimate price if item is flexible bundle"""
    quantity: int
    """Quantity of item, min is 1, and will default use 1 and ignore this quantity field if item is flexible bundle"""
    region: str
    """Country value from ISO countries"""
    return_url: str | None = None
    """URL to redirect the user to after completing real payment."""
    sandbox: bool | None = None
    """Whether this is a sandbox order that skips real payment processing."""
    section_id: str | None = None
    """Section Id, required if order consists of section item"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AdminOrderCreate":
        return cls(
            currency_code=d.get("currencyCode"),
            currency_namespace=d.get("currencyNamespace"),
            discount_codes=d.get("discountCodes", []),
            discounted_price=d.get("discountedPrice"),
            entitlement_platform=d.get("entitlementPlatform"),
            ext=d.get("ext"),
            item_id=d.get("itemId"),
            language=d.get("language"),
            options=OrderCreationOptions.from_dict(d["options"])
            if d.get("options")
            else None,
            platform=d.get("platform"),
            price=d.get("price"),
            quantity=d.get("quantity"),
            region=d.get("region"),
            return_url=d.get("returnUrl"),
            sandbox=d.get("sandbox"),
            section_id=d.get("sectionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.currency_namespace is not None:
            out["currencyNamespace"] = self.currency_namespace
        if self.discount_codes is not None:
            out["discountCodes"] = self.discount_codes
        if self.discounted_price is not None:
            out["discountedPrice"] = self.discounted_price
        if self.entitlement_platform is not None:
            out["entitlementPlatform"] = self.entitlement_platform
        if self.ext is not None:
            out["ext"] = self.ext
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.language is not None:
            out["language"] = self.language
        if self.options is not None:
            out["options"] = self.options.to_dict()
        if self.platform is not None:
            out["platform"] = self.platform
        if self.price is not None:
            out["price"] = self.price
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.region is not None:
            out["region"] = self.region
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.section_id is not None:
            out["sectionId"] = self.section_id
        return out
