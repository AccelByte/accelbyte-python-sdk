# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelfriendwithplatform_model import ModelFriendWithPlatform
from .modelpagination_model import ModelPagination


@dataclass(kw_only=True)
class ModelGetUserFriendsResponse:
    """Paginated list of a user's friends, including platform information."""

    friend_i_ds: list[str]
    """AccelByte user IDs of the friends."""
    friends: list[ModelFriendWithPlatform] | None = None
    """Friend records including platform information."""
    paging: ModelPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetUserFriendsResponse":
        return cls(
            friend_i_ds=d.get("friendIDs", []),
            friends=[
                ModelFriendWithPlatform.from_dict(x) for x in d.get("friends") or []
            ],
            paging=ModelPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.friend_i_ds is not None:
            out["friendIDs"] = self.friend_i_ds
        if self.friends is not None:
            out["friends"] = [x.to_dict() for x in self.friends]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
