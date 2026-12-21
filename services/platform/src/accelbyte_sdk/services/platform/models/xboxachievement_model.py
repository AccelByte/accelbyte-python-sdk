# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XboxAchievement:
    """Xbox achievement data including ID and percentage complete."""

    id_: str | None = None
    """Achievement id"""
    percent_complete: int | None = None
    """Complete percentage"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XboxAchievement":
        return cls(
            id_=d.get("id"),
            percent_complete=d.get("percentComplete"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.percent_complete is not None:
            out["percentComplete"] = self.percent_complete
        return out
