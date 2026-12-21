# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUser:
    """A user member within a game session, including their platform identity and session status."""

    id_: str
    """Unique identifier for the user."""
    platform_id: str
    """Third-party platform identifier."""
    platform_user_id: str
    """User identifier on the third-party platform."""
    previous_status: str | None = None
    """The user's session status before the most recent status change."""
    status: str
    """Current session status of the user."""
    status_v2: str
    """Current session status of the user, using the v2 status schema."""
    updated_at: str
    """Timestamp when the user's session record was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUser":
        return cls(
            id_=d.get("ID"),
            platform_id=d.get("PlatformID"),
            platform_user_id=d.get("PlatformUserID"),
            previous_status=d.get("PreviousStatus"),
            status=d.get("Status"),
            status_v2=d.get("StatusV2"),
            updated_at=d.get("UpdatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.platform_id is not None:
            out["PlatformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["PlatformUserID"] = self.platform_user_id
        if self.previous_status is not None:
            out["PreviousStatus"] = self.previous_status
        if self.status is not None:
            out["Status"] = self.status
        if self.status_v2 is not None:
            out["StatusV2"] = self.status_v2
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        return out
