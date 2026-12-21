# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayStationMultiServiceLabelsReconcileRequest:
    """Request to reconcile PlayStation IAP entitlements across multiple service labels."""

    currency_code: str | None = None
    """Product price currency"""
    price: float | None = None
    """Product price"""
    product_id: str | None = None
    """PlayStation product ID to reconcile."""
    service_labels: list[int] | None = None
    """List of service labels to reconcile entitlements across."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "PlayStationMultiServiceLabelsReconcileRequest":
        return cls(
            currency_code=d.get("currencyCode"),
            price=d.get("price"),
            product_id=d.get("productId"),
            service_labels=d.get("serviceLabels", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.price is not None:
            out["price"] = self.price
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.service_labels is not None:
            out["serviceLabels"] = self.service_labels
        return out
