# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsCreateTagResp:
    """Response body returned after creating a tag."""

    created_at: str
    """Timestamp when this tag was created."""
    name: str
    """Name of the created tag."""
    namespace: str
    """Namespace that owns the created tag."""
    owner: str
    """Owner scope of the created tag. Valid values are `CLIENT` and `SERVER`."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsCreateTagResp":
        return cls(
            created_at=d.get("createdAt"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            owner=d.get("owner"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.owner is not None:
            out["owner"] = self.owner
        return out
