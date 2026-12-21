# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GoogleReceiptResolveResult:
    """Result of resolving a Google Play receipt, indicating whether the system needs to consume the purchase."""

    need_consume: bool | None = None
    """If client side need consume this receipt's product by invoke Google Billing client's consumeAsync"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GoogleReceiptResolveResult":
        return cls(
            need_consume=d.get("needConsume"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.need_consume is not None:
            out["needConsume"] = self.need_consume
        return out
