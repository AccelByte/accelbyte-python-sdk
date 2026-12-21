# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFriendshipConnection:
    """Friendship connection record linking a friend to the subject user."""

    friend_id: str
    """AccelByte user ID of the friend."""
    subject_id: str
    """AccelByte user ID of the subject (the user who has the friend)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFriendshipConnection":
        return cls(
            friend_id=d.get("friendId"),
            subject_id=d.get("subjectId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.friend_id is not None:
            out["friendId"] = self.friend_id
        if self.subject_id is not None:
            out["subjectId"] = self.subject_id
        return out
