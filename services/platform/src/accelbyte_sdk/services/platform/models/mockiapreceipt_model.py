# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class MockIAPReceipt:
    """Mock IAP receipt for testing in-app purchase flows without a real platform transaction."""

    item_identity_type: str | None = None
    """Type of item identity used to identify the purchased product (e.g. SKU, ITEM_ID)."""
    language: str | None = None
    """BCP 47 language tag, e.g. en, en-US. Follows RFC5646 and IETF language tag conventions."""
    product_id: str
    """Product identifier of the purchased item on the platform store."""
    region: str | None = None
    """Country value from ISO countries"""
    transaction_id: str | None = None
    """Unique identifier for this mock purchase transaction."""
    type_: str
    """The IAP type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MockIAPReceipt":
        return cls(
            item_identity_type=d.get("itemIdentityType"),
            language=d.get("language"),
            product_id=d.get("productId"),
            region=d.get("region"),
            transaction_id=d.get("transactionId"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        if self.language is not None:
            out["language"] = self.language
        if self.product_id is not None:
            out["productId"] = self.product_id
        if self.region is not None:
            out["region"] = self.region
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.type_ is not None:
            out["type"] = self.type_
        return out
