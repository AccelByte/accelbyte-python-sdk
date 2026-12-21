# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APICreateTopicResponse:
    """Response returned after successfully creating a topic."""

    created_at: int
    """Topic creation timestamp. Format: ISO 8601."""
    created_by: str
    """Identifier of the user who created the topic."""
    description: str
    """Human-readable description of the topic."""
    is_channel: bool
    """Whether this topic is a channel."""
    is_joinable: bool
    """Whether users can join this topic freely."""
    name: str
    """Display name of the topic."""
    namespace: str
    """Namespace the topic belongs to."""
    topic_id: str
    """Unique identifier for the topic."""
    type_: str
    """Topic type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APICreateTopicResponse":
        return cls(
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            description=d.get("description"),
            is_channel=d.get("isChannel"),
            is_joinable=d.get("isJoinable"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            topic_id=d.get("topicId"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.description is not None:
            out["description"] = self.description
        if self.is_channel is not None:
            out["isChannel"] = self.is_channel
        if self.is_joinable is not None:
            out["isJoinable"] = self.is_joinable
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.type_ is not None:
            out["type"] = self.type_
        return out
