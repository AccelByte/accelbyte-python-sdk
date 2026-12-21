# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonQueryCursor:
    """Cursor used for keyset-based pagination."""

    cursor_time: str
    """Format is RFC3339Nano, example: 2006-01-02T15:04:05.999999999Z07:00"""
    user_id: str
    """AccelByte user ID of the last result in the previous page."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonQueryCursor":
        return cls(
            cursor_time=d.get("cursorTime"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cursor_time is not None:
            out["cursorTime"] = self.cursor_time
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
