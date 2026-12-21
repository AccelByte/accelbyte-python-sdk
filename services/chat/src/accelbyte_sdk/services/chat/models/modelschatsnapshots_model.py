# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelschatsnapshotmessage_model import ModelsChatSnapshotMessage


@dataclass(kw_only=True)
class ModelsChatSnapshots:
    """A snapshot of chat activity for a topic, including messages and member information."""

    chat_id: str
    """Unique identifier for the chat message that anchors this snapshot."""
    created_at: int
    """Snapshot creation timestamp. Format: ISO 8601."""
    joined_topics: list[str]
    """List of topic IDs the sender has joined."""
    messages: list[ModelsChatSnapshotMessage]
    """List of messages captured in this snapshot."""
    namespace: str
    """Namespace the snapshot belongs to."""
    sender_id: str
    """Unique identifier of the user who sent the chat."""
    ticket_id: str
    """Unique identifier for the moderation ticket associated with this snapshot."""
    topic_id: str
    """Unique identifier for the topic this snapshot belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChatSnapshots":
        return cls(
            chat_id=d.get("chatId"),
            created_at=d.get("createdAt"),
            joined_topics=d.get("joinedTopics", []),
            messages=[
                ModelsChatSnapshotMessage.from_dict(x) for x in d.get("messages") or []
            ],
            namespace=d.get("namespace"),
            sender_id=d.get("senderId"),
            ticket_id=d.get("ticketId"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chat_id is not None:
            out["chatId"] = self.chat_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.joined_topics is not None:
            out["joinedTopics"] = self.joined_topics
        if self.messages is not None:
            out["messages"] = [x.to_dict() for x in self.messages]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.sender_id is not None:
            out["senderId"] = self.sender_id
        if self.ticket_id is not None:
            out["ticketId"] = self.ticket_id
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out
