# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelscreatorfollowstate_model import ModelsCreatorFollowState


@dataclass(kw_only=True)
class ModelsCreatorResponse:
    """Full profile of a UGC content creator including follower counts, liked content totals, and follow state."""

    creator_follow_state: ModelsCreatorFollowState
    follow_count: int
    """Number of followers"""
    following_count: int
    """Number of other creators this creator is following."""
    id_: str
    """Unique identifier for the creator."""
    namespace: str
    """Namespace the creator belongs to."""
    parent_namespace: str
    """Parent namespace of the creator, used in cross-namespace scenarios."""
    total_liked_content: int
    """Total all other user's like to creator content"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreatorResponse":
        return cls(
            creator_follow_state=ModelsCreatorFollowState.from_dict(
                d["creatorFollowState"]
            )
            if d.get("creatorFollowState")
            else None,
            follow_count=d.get("followCount"),
            following_count=d.get("followingCount"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            parent_namespace=d.get("parentNamespace"),
            total_liked_content=d.get("totalLikedContent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.creator_follow_state is not None:
            out["creatorFollowState"] = self.creator_follow_state.to_dict()
        if self.follow_count is not None:
            out["followCount"] = self.follow_count
        if self.following_count is not None:
            out["followingCount"] = self.following_count
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.total_liked_content is not None:
            out["totalLikedContent"] = self.total_liked_content
        return out
