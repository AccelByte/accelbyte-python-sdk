# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUsersTopic:
    """A topic the user is or was a member of."""

    created_at: int | None = None
    """Creation time (Unix timestamp)."""
    created_by: str | None = None
    """User ID of the creator."""
    id_: str | None = None
    """Topic ID."""
    left_at: int | None = None
    """Time the user left the topic; 0 while the user is a member."""
    name: str | None = None
    """Topic name."""
    sub_type: str | None = None
    """Topic sub type."""
    type_: str | None = None
    """Topic type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUsersTopic":
        return cls(
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            id_=d.get("id"),
            left_at=d.get("leftAt"),
            name=d.get("name"),
            sub_type=d.get("subType"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.id_ is not None:
            out["id"] = self.id_
        if self.left_at is not None:
            out["leftAt"] = self.left_at
        if self.name is not None:
            out["name"] = self.name
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.type_ is not None:
            out["type"] = self.type_
        return out
