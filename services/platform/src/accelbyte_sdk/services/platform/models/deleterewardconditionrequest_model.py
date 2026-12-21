# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DeleteRewardConditionRequest:
    """Request to delete a specific reward condition by name and user."""

    condition_name: str | None = None
    """Name of the reward condition to delete."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DeleteRewardConditionRequest":
        return cls(
            condition_name=d.get("conditionName"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.condition_name is not None:
            out["conditionName"] = self.condition_name
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
