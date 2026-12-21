# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAdminPlayerRecordResponse:
    """Admin player record details including metadata and record value."""

    created_at: str
    """Timestamp of record creation. Format: ISO 8601."""
    key: str
    """Admin player record identifier"""
    namespace: str
    """Namespace of the game"""
    tags: list[str] | None = None
    """Tagging for admin player record"""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601."""
    user_id: str
    """User ID who owns the record"""
    value: dict[str, Any]
    """Admin player record data, should be in valid json format"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminPlayerRecordResponse":
        return cls(
            created_at=d.get("created_at"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            tags=d.get("tags", []),
            updated_at=d.get("updated_at"),
            user_id=d.get("user_id"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.key is not None:
            out["key"] = self.key
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        if self.user_id is not None:
            out["user_id"] = self.user_id
        if self.value is not None:
            out["value"] = self.value
        return out
