# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRecoveryStatusResponse:
    currency_code: str | None = None
    """Currency of the costs."""
    enabled: bool
    """Whether recovery is on for the challenge."""
    free_remaining: int | None = None
    """Free recoveries left this UTC month."""
    paid_remaining: int | None = None
    """Paid recoveries left this UTC month."""
    per_day_remaining: int | None = None
    """Recoveries left today (UTC)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRecoveryStatusResponse":
        return cls(
            currency_code=d.get("currencyCode"),
            enabled=d.get("enabled"),
            free_remaining=d.get("freeRemaining"),
            paid_remaining=d.get("paidRemaining"),
            per_day_remaining=d.get("perDayRemaining"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.free_remaining is not None:
            out["freeRemaining"] = self.free_remaining
        if self.paid_remaining is not None:
            out["paidRemaining"] = self.paid_remaining
        if self.per_day_remaining is not None:
            out["perDayRemaining"] = self.per_day_remaining
        return out
