# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMessageStats:
    """Delivery statistics for an inbox message."""

    id_: str
    """Unique identifier for the inbox message."""
    message_read: int
    """Number of users who have read the message."""
    message_stored: int
    """Number of users whose inbox contains this message."""
    notification_sent: int
    """Number of notifications sent for this message."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMessageStats":
        return cls(
            id_=d.get("id"),
            message_read=d.get("messageRead"),
            message_stored=d.get("messageStored"),
            notification_sent=d.get("notificationSent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.message_read is not None:
            out["messageRead"] = self.message_read
        if self.message_stored is not None:
            out["messageStored"] = self.message_stored
        if self.notification_sent is not None:
            out["notificationSent"] = self.notification_sent
        return out
