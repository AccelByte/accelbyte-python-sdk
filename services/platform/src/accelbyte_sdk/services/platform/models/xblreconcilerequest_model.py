# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblReconcileRequest:
    """Request to reconcile Xbox IAP purchases for a user."""

    currency_code: str | None = None
    """Product price currency"""
    price: float | None = None
    """Product price"""
    product_id: str | None = None
    """Unique identifier for the Xbox product."""
    xsts_token: str | None = None
    """XSTS token used to authenticate the Xbox user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblReconcileRequest":
        return cls(
            currency_code=d.get("currencyCode"),
            price=d.get("price"),
            product_id=d.get("productId"),
            xsts_token=d.get("xstsToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.price is not None:
            out["price"] = self.price
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.xsts_token is not None:
            out["xstsToken"] = self.xsts_token
        return out
