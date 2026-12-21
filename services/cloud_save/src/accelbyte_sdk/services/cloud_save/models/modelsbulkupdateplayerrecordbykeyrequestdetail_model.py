# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsBulkUpdatePlayerRecordByKeyRequestDetail:
    """Player record update detail for a bulk-by-key operation, containing the user ID and new record value."""

    user_id: str
    """User ID who owns the record, should follow UUID version 4 without hyphen format"""
    value: dict[str, Any]
    """Player record data, should be in valid json format"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsBulkUpdatePlayerRecordByKeyRequestDetail":
        return cls(
            user_id=d.get("user_id"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["user_id"] = self.user_id
        if self.value is not None:
            out["value"] = self.value
        return out
