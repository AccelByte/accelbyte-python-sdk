# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsRequestMember:
    """Member entry for a session or party creation request."""

    id_: str
    """AccelByte user ID of the member."""
    platform_id: str
    """Platform identifier for the member's gaming platform."""
    platform_user_id: str
    """Platform-specific user ID for the member."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsRequestMember":
        return cls(
            id_=d.get("ID"),
            platform_id=d.get("PlatformID"),
            platform_user_id=d.get("PlatformUserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.platform_id is not None:
            out["PlatformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["PlatformUserID"] = self.platform_user_id
        return out
