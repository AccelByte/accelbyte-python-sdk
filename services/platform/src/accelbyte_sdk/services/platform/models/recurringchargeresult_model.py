# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RecurringChargeResult:
    """Result of a recurring subscription charge attempt."""

    code: str | None = None
    """Code for fail to trigger"""
    detail: str | None = None
    """Detail for fail to trigger"""
    triggered: bool
    """Triggered or not"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RecurringChargeResult":
        return cls(
            code=d.get("code"),
            detail=d.get("detail"),
            triggered=d.get("triggered"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.detail is not None:
            out["detail"] = self.detail
        if self.triggered is not None:
            out["triggered"] = self.triggered
        return out
