# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBulkUpdatePlayerRecordByKeyResponse:
    """Result of a single player record update in a bulk-by-key operation."""

    detail: dict[str, Any]
    """Detail if the update operation failed"""
    success: bool
    """Success state of the update operation"""
    user_id: str
    """User ID who owns the record"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsBulkUpdatePlayerRecordByKeyResponse":
        return cls(
            detail=d.get("detail"),
            success=d.get("success"),
            user_id=d.get("user_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.detail is not None:
            out["detail"] = self.detail
        if self.success is not None:
            out["success"] = self.success
        if self.user_id is not None:
            out["user_id"] = self.user_id
        return out
