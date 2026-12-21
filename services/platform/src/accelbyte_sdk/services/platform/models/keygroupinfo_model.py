# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class KeyGroupInfo:
    """Key group record for managing batches of redemption keys, including status, tags, and sale booth assignment."""

    booth_name: str
    """Name of the sale booth to which this key group belongs."""
    created_at: str
    """Timestamp when this key group was created. Format: ISO 8601."""
    description: str | None = None
    """description"""
    id_: str
    """Unique identifier for this key group."""
    name: str
    """Display name of this key group."""
    namespace: str
    """Game namespace."""
    status: str
    """Current status of this key group. Valid values: ACTIVE, INACTIVE."""
    tags: list[str] | None = None
    """Tags associated with this key group for filtering."""
    updated_at: str
    """Timestamp when this key group was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "KeyGroupInfo":
        return cls(
            booth_name=d.get("boothName"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.booth_name is not None:
            out["boothName"] = self.booth_name
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
