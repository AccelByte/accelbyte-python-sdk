# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkUserStatItemByStatCodes:
    """Request body for retrieving stat items for a user by stat code."""

    stat_codes: list[str] | None = None
    """List of stat codes to retrieve stat items for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkUserStatItemByStatCodes":
        return cls(
            stat_codes=d.get("statCodes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.stat_codes is not None:
            out["statCodes"] = self.stat_codes
        return out
