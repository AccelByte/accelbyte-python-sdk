# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelscontentsnapshot_model import ModelsContentSnapshot


@dataclass(kw_only=True)
class ModelsContentVersionResponse:
    """A snapshot of a content entry at a specific version, including the version identifier, content state, and last updated timestamp."""

    content: ModelsContentSnapshot
    id_: str
    """Unique identifier for the content version."""
    updated_at: str
    """Timestamp when the version was last updated. Format: ISO 8601 (RFC 3339)."""
    version: str
    """Version identifier for the content."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentVersionResponse":
        return cls(
            content=ModelsContentSnapshot.from_dict(d["content"])
            if d.get("content")
            else None,
            id_=d.get("id"),
            updated_at=d.get("updatedAt"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content is not None:
            out["content"] = self.content.to_dict()
        if self.id_ is not None:
            out["id"] = self.id_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.version is not None:
            out["version"] = self.version
        return out
