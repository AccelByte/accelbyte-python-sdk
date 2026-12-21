# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsTagResponse:
    """Tag metadata returned by tag listing endpoints."""

    created_at: str
    """Timestamp marking tag creation."""
    name: str
    """Tag name."""
    namespace: str
    """Namespace that owns the tag."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTagResponse":
        return cls(
            created_at=d.get("createdAt"),
            name=d.get("name"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
