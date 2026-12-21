# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .debitbycurrencycoderequest_model import DebitByCurrencyCodeRequest


@dataclass(kw_only=True)
class DebitResult:
    """Result of a wallet debit operation, including the applied request details."""

    currency_code: str | None = None
    """Currency code of the debited amount."""
    reason: str | None = None
    """Reason provided for the debit operation."""
    request: DebitByCurrencyCodeRequest | None = None
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DebitResult":
        return cls(
            currency_code=d.get("currencyCode"),
            reason=d.get("reason"),
            request=DebitByCurrencyCodeRequest.from_dict(d["request"])
            if d.get("request")
            else None,
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.reason is not None:
            out["reason"] = self.reason
        if self.request is not None:
            out["request"] = self.request.to_dict()
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
