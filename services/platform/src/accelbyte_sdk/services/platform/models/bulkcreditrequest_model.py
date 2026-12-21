# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditrequest_model import CreditRequest


@dataclass(kw_only=True)
class BulkCreditRequest:
    """Request body for crediting virtual currency to multiple users in a single operation."""

    credit_request: CreditRequest | None = None
    currency_code: str | None = None
    """ISO 4217 currency code of the virtual currency to credit."""
    user_ids: list[str] | None = None
    """List of AccelByte user IDs to receive the credit."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkCreditRequest":
        return cls(
            credit_request=CreditRequest.from_dict(d["creditRequest"])
            if d.get("creditRequest")
            else None,
            currency_code=d.get("currencyCode"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_request is not None:
            out["creditRequest"] = self.credit_request.to_dict()
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
