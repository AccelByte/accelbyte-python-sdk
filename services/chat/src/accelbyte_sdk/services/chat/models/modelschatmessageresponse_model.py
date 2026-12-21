# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsChatMessageResponse:
    """A single chat message within a topic."""

    from_: str
    """User ID of the message sender."""
    id_: str
    """Unique identifier for the chat message."""
    message: str
    """Text content of the chat message."""
    metadata: list[int] | None = None
    read_at: int | None = None
    """Unix timestamp in milliseconds of when the user read the message."""
    received_at: int | None = None
    """Unix timestamp in milliseconds of when the server received the message."""
    topic_id: str
    """Unique identifier of the topic this message belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChatMessageResponse":
        return cls(
            from_=d.get("from"),
            id_=d.get("id"),
            message=d.get("message"),
            metadata=d.get("metadata", []),
            read_at=d.get("readAt"),
            received_at=d.get("receivedAt"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.from_ is not None:
            out["from"] = self.from_
        if self.id_ is not None:
            out["id"] = self.id_
        if self.message is not None:
            out["message"] = self.message
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.read_at is not None:
            out["readAt"] = self.read_at
        if self.received_at is not None:
            out["receivedAt"] = self.received_at
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out
