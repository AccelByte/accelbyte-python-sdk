# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulfillbundleditemresult_model import FulfillBundledItemResult


@dataclass(kw_only=True)
class FulfillItemResult:
    """Result of a single item fulfillment, including any errors and fulfilled items."""

    error: str | None = None
    """Error message if the item fulfillment failed."""
    error_code: int | None = None
    http_status: int | None = None
    item_id: str | None = None
    """Unique identifier for the fulfilled item."""
    item_sku: str | None = None
    """Stock-keeping unit identifier for the fulfilled item."""
    items: list[FulfillBundledItemResult] | None = None
    """Fulfilled sub-items from the fulfillment."""
    message_variables: dict[str, str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillItemResult":
        return cls(
            error=d.get("error"),
            error_code=d.get("errorCode"),
            http_status=d.get("httpStatus"),
            item_id=d.get("itemId"),
            item_sku=d.get("itemSku"),
            items=[FulfillBundledItemResult.from_dict(x) for x in d.get("items") or []],
            message_variables=d.get("messageVariables"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error is not None:
            out["error"] = self.error
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.http_status is not None:
            out["httpStatus"] = self.http_status
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_sku is not None:
            out["itemSku"] = self.item_sku
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables
        return out
