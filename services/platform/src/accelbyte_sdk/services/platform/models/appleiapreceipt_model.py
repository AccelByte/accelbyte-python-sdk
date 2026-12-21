# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AppleIAPReceipt:
    """Apple App Store receipt submitted for IAP validation."""

    exclude_old_transactions: bool | None = None
    """Only used for iOS7 style app receipts that contain auto-renewable or non-renewing subscriptions. If value is true, response includes only the latest renewal transaction for any subscriptions."""
    language: str | None = None
    """Language code for this request. Format: IETF language tag (e.g., en, en-US)."""
    product_id: str
    """Identifier of the purchased product."""
    receipt_data: str
    """The base64 encoded receipt data"""
    region: str | None = None
    """Country value from ISO countries"""
    transaction_id: str
    """Identifier of the purchase transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppleIAPReceipt":
        return cls(
            exclude_old_transactions=d.get("excludeOldTransactions"),
            language=d.get("language"),
            product_id=d.get("productId"),
            receipt_data=d.get("receiptData"),
            region=d.get("region"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.exclude_old_transactions is not None:
            out["excludeOldTransactions"] = self.exclude_old_transactions
        if self.language is not None:
            out["language"] = self.language
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.receipt_data is not None:
            out["receiptData"] = self.receipt_data
        if self.region is not None:
            out["region"] = self.region
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
