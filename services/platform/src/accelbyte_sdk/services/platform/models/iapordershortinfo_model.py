# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class IAPOrderShortInfo:
    """Abbreviated IAP order record with order number and current status."""

    iap_order_no: str | None = None
    """The AGS IAP order number."""
    status: str | None = None
    """Current processing status of the IAP order."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IAPOrderShortInfo":
        return cls(
            iap_order_no=d.get("iapOrderNo"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.iap_order_no is not None:
            out["iapOrderNo"] = self.iap_order_no
        if self.status is not None:
            out["status"] = self.status
        return out
