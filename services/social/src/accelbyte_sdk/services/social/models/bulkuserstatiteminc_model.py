# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkUserStatItemInc:
    """Request body for incrementing a stat item value for a specific user."""

    inc: float | None = None
    """Amount to increment the stat item value by."""
    stat_code: str
    """The stat code associated with this operation."""
    user_id: str
    """AccelByte user ID associated with this operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkUserStatItemInc":
        return cls(
            inc=d.get("inc"),
            stat_code=d.get("statCode"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.inc is not None:
            out["inc"] = self.inc
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
