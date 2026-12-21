# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGameRecordResponse:
    """Game record details including metadata and record value."""

    created_at: str
    """Timestamp of record creation. Format: ISO 8601."""
    key: str
    """Game record identifier"""
    namespace: str
    """Namespace of the game"""
    set_by: str | None = None
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    tags: list[str] | None = None
    """Tagging for game record"""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601."""
    value: dict[str, Any]
    """Game record data, should be in valid json format"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameRecordResponse":
        return cls(
            created_at=d.get("created_at"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
            updated_at=d.get("updated_at"),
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
        if self.set_by is not None:
            out["set_by"] = self.set_by
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
