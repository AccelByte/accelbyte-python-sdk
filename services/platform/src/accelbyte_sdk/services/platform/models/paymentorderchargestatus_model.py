# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderChargeStatus:
    """Current charge status of a payment order."""

    charging: bool | None = None
    """Whether the order charge is in progress."""
    status: str | None = None
    """Current payment order status."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderChargeStatus":
        return cls(
            charging=d.get("charging"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.charging is not None:
            out["charging"] = self.charging
        if self.status is not None:
            out["status"] = self.status
        return out
