# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNotification:
    """Notification message delivered to a user or party."""

    from_: str | None = None
    """Sender's user ID or service identifier."""
    payload: str | None = None
    """Notification content as a JSON-encoded string."""
    sent_at_ms: int | None = None
    """Timestamp when the service sent the notification, in milliseconds since epoch."""
    to: str | None = None
    """Recipient's user ID."""
    topic: str | None = None
    """Topic name associated with this notification."""
    type_: str
    """Notification type identifier."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNotification":
        return cls(
            from_=d.get("from"),
            payload=d.get("payload"),
            sent_at_ms=d.get("sentAtMs"),
            to=d.get("to"),
            topic=d.get("topic"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.from_ is not None:
            out["from"] = self.from_
        if self.payload is not None:
            out["payload"] = self.payload
        if self.sent_at_ms is not None:
            out["sentAtMs"] = self.sent_at_ms
        if self.to is not None:
            out["to"] = self.to
        if self.topic is not None:
            out["topic"] = self.topic
        if self.type_ is not None:
            out["type"] = self.type_
        return out
