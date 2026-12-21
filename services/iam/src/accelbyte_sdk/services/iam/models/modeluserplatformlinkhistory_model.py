# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserPlatformLinkHistory:
    """Record of a platform account link or unlink action performed on a user account."""

    action: str
    """Action performed on the platform link. Valid values: LINK, UNLINK."""
    actor: str
    """Identifier of the actor who performed the action."""
    actor_type: str
    """Actor who performed the action."""
    created_at: int
    """Unix timestamp of the link action."""
    namespace: str
    """Namespace the link history record belongs to."""
    platform: str
    """Name of the third-party platform."""
    platform_display_name: str
    """Display name of the platform account at the time of the action."""
    platform_id: str
    """Third-party platform identifier."""
    platform_user_id: str
    """User identifier on the third-party platform."""
    publisher_user_id: str
    """Unique identifier for the publisher-namespace user account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserPlatformLinkHistory":
        return cls(
            action=d.get("action"),
            actor=d.get("actor"),
            actor_type=d.get("actorType"),
            created_at=d.get("createdAt"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            platform_display_name=d.get("platformDisplayName"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
            publisher_user_id=d.get("publisherUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.actor is not None:
            out["actor"] = self.actor
        if self.actor_type is not None:
            out["actorType"] = self.actor_type
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.publisher_user_id is not None:
            out["publisherUserId"] = self.publisher_user_id
        return out
