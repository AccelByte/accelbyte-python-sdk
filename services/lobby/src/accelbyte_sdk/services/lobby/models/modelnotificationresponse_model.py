# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNotificationResponse:
    """Notification record with metadata for tracking and display."""

    from_: str | None = None
    """Sender's user ID or service identifier."""
    id_: str | None = None
    """Unique identifier for the notification."""
    lobby_session_id: str | None = None
    """Lobby session ID associated with this notification."""
    login_type: str | None = None
    """Login category of the session that received the notification."""
    payload: str | None = None
    """Notification content as a JSON-encoded string."""
    reconnect_from_code: int | None = None
    """Disconnect code that triggered a reconnect, if applicable."""
    sent_at: str | None = None
    """Timestamp when the service sent the notification. Format: ISO 8601."""
    sequence_id: int
    """Unique sequence identifier for deduplication and ordering."""
    sequence_number: int
    """Incremental sequence number within the current session."""
    to: str | None = None
    """Recipient's user ID."""
    topic: str | None = None
    """Topic name associated with this notification."""
    type_: str
    """Notification type identifier."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNotificationResponse":
        return cls(
            from_=d.get("from"),
            id_=d.get("id"),
            lobby_session_id=d.get("lobbySessionID"),
            login_type=d.get("loginType"),
            payload=d.get("payload"),
            reconnect_from_code=d.get("reconnectFromCode"),
            sent_at=d.get("sentAt"),
            sequence_id=d.get("sequenceID"),
            sequence_number=d.get("sequenceNumber"),
            to=d.get("to"),
            topic=d.get("topic"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.from_ is not None:
            out["from"] = self.from_
        if self.id_ is not None:
            out["id"] = self.id_
        if self.lobby_session_id is not None:
            out["lobbySessionID"] = self.lobby_session_id
        if self.login_type is not None:
            out["loginType"] = self.login_type
        if self.payload is not None:
            out["payload"] = self.payload
        if self.reconnect_from_code is not None:
            out["reconnectFromCode"] = self.reconnect_from_code
        if self.sent_at is not None:
            out["sentAt"] = self.sent_at
        if self.sequence_id is not None:
            out["sequenceID"] = self.sequence_id
        if self.sequence_number is not None:
            out["sequenceNumber"] = self.sequence_number
        if self.to is not None:
            out["to"] = self.to
        if self.topic is not None:
            out["topic"] = self.topic
        if self.type_ is not None:
            out["type"] = self.type_
        return out
