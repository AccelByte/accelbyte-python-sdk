# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelBulkFriendsRequest:
    """List of friend user IDs for a bulk friend operation."""

    friend_ids: list[str]
    """User IDs of the friends to add or remove in bulk."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelBulkFriendsRequest":
        return cls(
            friend_ids=d.get("friendIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.friend_ids is not None:
            out["friendIds"] = self.friend_ids
        return out
