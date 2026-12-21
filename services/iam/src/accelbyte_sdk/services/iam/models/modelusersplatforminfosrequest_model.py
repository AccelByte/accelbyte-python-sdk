# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUsersPlatformInfosRequest:
    """Request to retrieve platform account information for the specified users."""

    platform_id: str | None = None
    """Third-party platform identifier."""
    user_ids: list[str]
    """Max count 100"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUsersPlatformInfosRequest":
        return cls(
            platform_id=d.get("platformId"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
