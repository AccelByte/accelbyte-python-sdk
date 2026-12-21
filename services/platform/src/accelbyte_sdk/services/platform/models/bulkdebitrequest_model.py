# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .debitbycurrencycoderequest_model import DebitByCurrencyCodeRequest


@dataclass(kw_only=True)
class BulkDebitRequest:
    """Request body for debiting virtual currency from multiple users in a single operation."""

    currency_code: str | None = None
    """ISO 4217 currency code of the virtual currency to debit."""
    request: DebitByCurrencyCodeRequest | None = None
    user_ids: list[str] | None = None
    """List of AccelByte user IDs to debit."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkDebitRequest":
        return cls(
            currency_code=d.get("currencyCode"),
            request=DebitByCurrencyCodeRequest.from_dict(d["request"])
            if d.get("request")
            else None,
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.request is not None:
            out["request"] = self.request.to_dict()
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
