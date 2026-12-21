# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserGetFriendshipStatusResponse:
    """Friendship status between the current user and another user."""

    code: int
    """Numeric code representing the friendship status."""
    name: str
    """Human-readable label for the friendship status, such as friend, outgoing, or incoming."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserGetFriendshipStatusResponse":
        return cls(
            code=d.get("code"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.name is not None:
            out["name"] = self.name
        return out
