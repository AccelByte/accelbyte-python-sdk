# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AppleIAPRequest:
    """Apple IAP receipt data containing the transaction identifier."""

    transaction_id: str
    """Identifier of the purchase transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppleIAPRequest":
        return cls(
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
