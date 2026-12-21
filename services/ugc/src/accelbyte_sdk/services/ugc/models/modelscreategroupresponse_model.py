# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCreateGroupResponse:
    """Response returned after successfully creating a content group."""

    contents: list[str]
    """List of content entries in the group."""
    created_at: str
    """Creation timestamp in ISO 8601 (RFC 3339) format."""
    id_: str
    """Unique identifier for the content group."""
    name: str
    """Display name of the content group."""
    namespace: str
    """Namespace the group belongs to."""
    parent_namespace: str
    """Parent namespace of the group, used in cross-namespace scenarios."""
    user_id: str
    """AccelByte user ID of the group creator."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateGroupResponse":
        return cls(
            contents=d.get("contents", []),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            parent_namespace=d.get("parentNamespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.contents is not None:
            out["contents"] = self.contents
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
