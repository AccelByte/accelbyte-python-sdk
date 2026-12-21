# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFriendWithPlatform:
    """Friend record linking a user to their platform identifier."""

    platform_id: str
    """Third-party platform identifier."""
    user_id: str
    """AccelByte user ID of the friend."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFriendWithPlatform":
        return cls(
            platform_id=d.get("platformId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
