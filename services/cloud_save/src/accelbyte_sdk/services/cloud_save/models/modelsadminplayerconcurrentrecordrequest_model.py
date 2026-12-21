# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAdminPlayerConcurrentRecordRequest:
    """Admin OCC write data for player records. Includes the new record value and the `updatedAt` precondition for concurrency control."""

    tags: list[str] | None = None
    """Tagging for admin player record"""
    updated_at: str
    """Precondition for concurrent request, updatedAt should be the same as record's updatedAt"""
    value: dict[str, Any]
    """Admin player record data, should be in valid json format"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminPlayerConcurrentRecordRequest":
        return cls(
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
