# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkStatItemReset:
    """Request body for resetting a stat item to its default value."""

    stat_code: str
    """The stat code identifying the stat item to reset."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkStatItemReset":
        return cls(
            stat_code=d.get("statCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        return out
