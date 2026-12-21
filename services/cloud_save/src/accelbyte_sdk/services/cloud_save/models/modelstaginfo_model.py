# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsTagInfo:
    """Tag entry with its creation timestamp."""

    created_at: str
    """Timestamp of tag creation. Format: ISO 8601."""
    tag: str
    """The tag label string applied to categorise records."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTagInfo":
        return cls(
            created_at=d.get("created_at"),
            tag=d.get("tag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.tag is not None:
            out["tag"] = self.tag
        return out
