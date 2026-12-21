# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserUnbanCreateRequest:
    """Request to remove an active ban from a user account."""

    ban_id: str
    """Ban record ID."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserUnbanCreateRequest":
        return cls(
            ban_id=d.get("banId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban_id is not None:
            out["banId"] = self.ban_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
