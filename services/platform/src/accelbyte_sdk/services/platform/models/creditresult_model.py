# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditrequest_model import CreditRequest


@dataclass(kw_only=True)
class CreditResult:
    """Result of a currency credit operation for a single user."""

    credit_request: CreditRequest | None = None
    currency_code: str | None = None
    """ISO 4217 currency code of the credited virtual currency."""
    reason: str | None = None
    """Reason for the credit operation."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreditResult":
        return cls(
            credit_request=CreditRequest.from_dict(d["creditRequest"])
            if d.get("creditRequest")
            else None,
            currency_code=d.get("currencyCode"),
            reason=d.get("reason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_request is not None:
            out["creditRequest"] = self.credit_request.to_dict()
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.reason is not None:
            out["reason"] = self.reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
