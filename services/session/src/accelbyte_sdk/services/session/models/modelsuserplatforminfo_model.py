# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserPlatformInfo:
    """The user's active gaming platform and corresponding platform identity."""

    name: str
    """Name of the platform."""
    user_id: str
    """AccelByte user ID of the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserPlatformInfo":
        return cls(
            name=d.get("name"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
