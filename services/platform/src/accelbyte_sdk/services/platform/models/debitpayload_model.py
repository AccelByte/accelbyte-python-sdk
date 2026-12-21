# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DebitPayload:
    """Payload specifying the amount and currency to debit from a platform wallet."""

    count: int
    """Number of currency units to debit."""
    currency_code: str
    """Currency code of the amount to debit."""
    wallet_platform: str
    """Platform wallet to debit. Valid values: Epic, GooglePlay, IOS, Nintendo, Oculus, Other, Playstation, Steam, Xbox."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DebitPayload":
        return cls(
            count=d.get("count"),
            currency_code=d.get("currencyCode"),
            wallet_platform=d.get("walletPlatform"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.wallet_platform is not None:
            out["walletPlatform"] = self.wallet_platform
        return out
