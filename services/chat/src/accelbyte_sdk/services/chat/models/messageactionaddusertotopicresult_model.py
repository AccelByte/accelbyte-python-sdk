# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class MessageActionAddUserToTopicResult:
    """Result of adding a user to a topic."""

    processed: int
    """Whether the action was successfully processed."""
    topic_id: str
    """Unique identifier for the topic."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "MessageActionAddUserToTopicResult":
        return cls(
            processed=d.get("processed"),
            topic_id=d.get("topicId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.processed is not None:
            out["processed"] = self.processed
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
