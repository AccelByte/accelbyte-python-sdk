# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonTagResponse:
    """Tag associated with a namespace."""

    created_at: str
    """Tag creation timestamp, in ISO 8601 (RFC 3339) format."""
    id_: str
    """Unique identifier for the tag."""
    namespace: str
    """Namespace the tag belongs to."""
    tag_name: str
    """Display name of the tag."""
    updated_at: str
    """Timestamp when the tag was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonTagResponse":
        return cls(
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            tag_name=d.get("tagName"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.tag_name is not None:
            out["tagName"] = self.tag_name
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
