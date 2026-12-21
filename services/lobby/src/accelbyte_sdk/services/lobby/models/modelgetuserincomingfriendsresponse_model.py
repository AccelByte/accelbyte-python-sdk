# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelpagination_model import ModelPagination


@dataclass(kw_only=True)
class ModelGetUserIncomingFriendsResponse:
    """Paginated list of pending incoming friend requests for the current user."""

    friend_i_ds: list[str]
    """AccelByte user IDs of users who sent friend requests."""
    paging: ModelPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetUserIncomingFriendsResponse":
        return cls(
            friend_i_ds=d.get("friendIDs", []),
            paging=ModelPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.friend_i_ds is not None:
            out["friendIDs"] = self.friend_i_ds
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
