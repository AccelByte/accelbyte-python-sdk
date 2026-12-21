# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserKeyRequest:
    """User ID and their corresponding record keys for a bulk operation."""

    keys: list[str]
    """Record keys to retrieve for this user."""
    user_id: str
    """User ID who owns the record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserKeyRequest":
        return cls(
            keys=d.get("keys", []),
            user_id=d.get("user_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.keys is not None:
            out["keys"] = self.keys
        if self.user_id is not None:
            out["user_id"] = self.user_id
        return out
