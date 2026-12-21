# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsChannelTopicResponse:
    """Details of a channel-type topic."""

    created_at: int
    """Topic creation timestamp. Format: ISO 8601."""
    created_by: str
    """Identifier of the user who created the topic."""
    description: str
    """Human-readable description of the topic."""
    is_joinable: bool
    """Whether users can join this topic freely."""
    message_per_minutes: float
    """Maximum message throughput per minute."""
    name: str
    """Display name of the topic."""
    namespace: str
    """Namespace the topic belongs to."""
    shard_limit: int
    """Maximum shards for this topic."""
    shard_number: int
    """Current number of shards used by this topic."""
    topic_id: str
    """Unique identifier for the topic."""
    total_member: int
    """Total number of members in this topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChannelTopicResponse":
        return cls(
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            description=d.get("description"),
            is_joinable=d.get("isJoinable"),
            message_per_minutes=d.get("messagePerMinutes"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            shard_limit=d.get("shardLimit"),
            shard_number=d.get("shardNumber"),
            topic_id=d.get("topicId"),
            total_member=d.get("totalMember"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.description is not None:
            out["description"] = self.description
        if self.is_joinable is not None:
            out["isJoinable"] = self.is_joinable
        if self.message_per_minutes is not None:
            out["messagePerMinutes"] = self.message_per_minutes
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.shard_limit is not None:
            out["shardLimit"] = self.shard_limit
        if self.shard_number is not None:
            out["shardNumber"] = self.shard_number
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.total_member is not None:
            out["totalMember"] = self.total_member
        return out
