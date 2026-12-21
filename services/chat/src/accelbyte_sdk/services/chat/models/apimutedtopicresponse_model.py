# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIMutedTopicResponse:
    """A topic where the current user is muted."""

    expiration_time: int
    """Timestamp when the mute expires. Format: ISO 8601."""
    remaining_time: int
    """Remaining mute duration in seconds."""
    topic_id: str
    """Unique identifier for the topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMutedTopicResponse":
        return cls(
            expiration_time=d.get("expirationTime"),
            remaining_time=d.get("remainingTime"),
            topic_id=d.get("topicId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.expiration_time is not None:
            out["expirationTime"] = self.expiration_time
        if self.remaining_time is not None:
            out["remainingTime"] = self.remaining_time
        if self.topic_id is not None:
            out["topicId"] = self.topic_id
        return out
