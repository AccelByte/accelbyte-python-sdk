# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNotificationTopicResponseV1:
    """Notification topic record with its name, namespace, and description."""

    created_at: int
    """Timestamp when the system created the topic, in seconds since epoch."""
    description: str
    namespace: str
    """Namespace the topic belongs to."""
    topic_name: str
    """Topic name, should be alphabets, no special char except underscore, uppercase and no spacing"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNotificationTopicResponseV1":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            namespace=d.get("namespace"),
            topic_name=d.get("topicName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.topic_name is not None:
            out["topicName"] = self.topic_name
        return out
