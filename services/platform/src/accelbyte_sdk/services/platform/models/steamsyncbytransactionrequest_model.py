# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamSyncByTransactionRequest:
    """Request to sync a Steam purchase by transaction ID."""

    app_id: str | None = None
    """The steam app id that owns the order. Optional: it is resolved from the stored order when omitted, and falls back to the namespace default app id"""
    order_id: str
    """Unique 64-bit ID for steam order"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamSyncByTransactionRequest":
        return cls(
            app_id=d.get("appId"),
            order_id=d.get("orderId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.order_id is not None:
            out["orderId"] = self.order_id
        return out
