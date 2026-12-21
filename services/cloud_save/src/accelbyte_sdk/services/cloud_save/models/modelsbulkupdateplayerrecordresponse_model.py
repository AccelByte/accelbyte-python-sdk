# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBulkUpdatePlayerRecordResponse:
    """Result of a single player record update in a bulk operation."""

    detail: dict[str, Any]
    """Detail if the update operation failed"""
    key: str
    """Player record identifier"""
    success: bool
    """Success state of the update operation"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkUpdatePlayerRecordResponse":
        return cls(
            detail=d.get("detail"),
            key=d.get("key"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.detail is not None:
            out["detail"] = self.detail
        if self.key is not None:
            out["key"] = self.key
        if self.success is not None:
            out["success"] = self.success
        return out
