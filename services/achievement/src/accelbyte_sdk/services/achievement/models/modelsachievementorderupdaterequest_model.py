# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAchievementOrderUpdateRequest:
    """Request body for updating an achievement's display order."""

    target_order: int
    """New list order for the achievement."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAchievementOrderUpdateRequest":
        return cls(
            target_order=d.get("targetOrder"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.target_order is not None:
            out["targetOrder"] = self.target_order
        return out
