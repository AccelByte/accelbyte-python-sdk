# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentOrderPaidResult:
    """Result of a payment order paid operation."""

    charging: bool
    """Whether the order charge is in progress."""
    success: bool
    """Whether the payment processed successfully."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentOrderPaidResult":
        return cls(
            charging=d.get("charging"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.charging is not None:
            out["charging"] = self.charging
        if self.success is not None:
            out["success"] = self.success
        return out
