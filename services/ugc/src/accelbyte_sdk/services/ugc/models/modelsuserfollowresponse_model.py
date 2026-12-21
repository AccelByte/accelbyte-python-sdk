# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserFollowResponse:
    """Response returned after a follow or unfollow action."""

    follow_status: bool
    """Whether the current user is now following the creator."""
    user_id: str
    """AccelByte user ID of the creator the user is following or unfollowing."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserFollowResponse":
        return cls(
            follow_status=d.get("followStatus"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.follow_status is not None:
            out["followStatus"] = self.follow_status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
