# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelscategoryhook_model import ModelsCategoryHook


@dataclass(kw_only=True)
class ModelsGetInboxCategoriesResponseItem:
    """An inbox category configuration item."""

    enabled: bool
    """Whether this inbox category is active."""
    expires_in: int
    """Duration in nanoseconds before inbox messages in this category expire (minimum 1s = 1000000000)."""
    hook: ModelsCategoryHook | None = None
    json_schema: dict[str, Any] | None = None
    """JSON Schema definition for validating messages in this category."""
    name: str
    """Name of the inbox category."""
    save_inbox: bool
    """Whether the service saves messages in this category to the user's inbox."""
    send_notification: bool
    """Whether the service sends a notification when a message arrives in this category."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetInboxCategoriesResponseItem":
        return cls(
            enabled=d.get("enabled"),
            expires_in=d.get("expiresIn"),
            hook=ModelsCategoryHook.from_dict(d["hook"]) if d.get("hook") else None,
            json_schema=d.get("jsonSchema"),
            name=d.get("name"),
            save_inbox=d.get("saveInbox"),
            send_notification=d.get("sendNotification"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.expires_in is not None:
            out["expiresIn"] = self.expires_in
        if self.hook is not None:
            out["hook"] = self.hook.to_dict()
        if self.json_schema is not None:
            out["jsonSchema"] = self.json_schema
        if self.name is not None:
            out["name"] = self.name
        if self.save_inbox is not None:
            out["saveInbox"] = self.save_inbox
        if self.send_notification is not None:
            out["sendNotification"] = self.send_notification
        return out
