# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderUpdate:
    """A DTO object for updating order API call."""

    status: str
    """Updated order status."""
    status_reason: str
    """Update status reason"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderUpdate":
        return cls(
            status=d.get("status"),
            status_reason=d.get("statusReason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        return out
