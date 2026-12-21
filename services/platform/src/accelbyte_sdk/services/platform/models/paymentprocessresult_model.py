# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentProcessResult:
    """Result of a payment processing operation."""

    pending: bool
    """Payment request process is pending"""
    reason: str | None = None
    """Failed reason"""
    redirect_url: str | None = None
    """Redirect url, exists when pending is true"""
    success: bool
    """Payment request process result"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentProcessResult":
        return cls(
            pending=d.get("pending"),
            reason=d.get("reason"),
            redirect_url=d.get("redirectUrl"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.pending is not None:
            out["pending"] = self.pending
        if self.reason is not None:
            out["reason"] = self.reason
        if self.redirect_url is not None:
            out["redirectUrl"] = self.redirect_url
        if self.success is not None:
            out["success"] = self.success
        return out
