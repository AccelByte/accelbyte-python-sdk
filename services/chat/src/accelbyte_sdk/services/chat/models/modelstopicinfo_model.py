# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .topicinfomember_model import TopicInfoMember


@dataclass(kw_only=True)
class ModelsTopicInfo:
    """Information about a chat topic."""

    created_at: int
    """Topic creation timestamp. Format: ISO 8601."""
    deleted_at: int | None = None
    """Topic deletion timestamp, if applicable. Format: ISO 8601."""
    id_: str
    """Unique identifier for the topic."""
    members: list[TopicInfoMember] | None = None
    """List of user IDs who are members of this topic."""
    name: str
    """Display name of the topic."""
    sub_type: str
    """Sub-classification of the topic type."""
    type_: str
    """Topic type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTopicInfo":
        return cls(
            created_at=d.get("createdAt"),
            deleted_at=d.get("deletedAt"),
            id_=d.get("id"),
            members=[TopicInfoMember.from_dict(x) for x in d.get("members") or []],
            name=d.get("name"),
            sub_type=d.get("subType"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.deleted_at is not None:
            out["deletedAt"] = self.deleted_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.members is not None:
            out["members"] = [x.to_dict() for x in self.members]
        if self.name is not None:
            out["name"] = self.name
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.type_ is not None:
            out["type"] = self.type_
        return out
