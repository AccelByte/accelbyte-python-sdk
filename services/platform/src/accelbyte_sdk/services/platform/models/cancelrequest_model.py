# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CancelRequest:
    """Request body for cancelling an order or subscription, including an optional reason and immediate cancellation flag."""

    immediate: bool | None = None
    """Immediate, default false"""
    reason: str | None = None
    """Cancel reason"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CancelRequest":
        return cls(
            immediate=d.get("immediate"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.immediate is not None:
            out["immediate"] = self.immediate
        if self.reason is not None:
            out["reason"] = self.reason
        return out
