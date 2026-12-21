# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TopicInfoMember:
    """Membership record for a user within a topic."""

    left_at: int | None = None
    """Unix timestamp (milliseconds) when the user left the topic."""
    user_id: str
    """AccelByte user ID of the topic member."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TopicInfoMember":
        return cls(
            left_at=d.get("leftAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.left_at is not None:
            out["leftAt"] = self.left_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
