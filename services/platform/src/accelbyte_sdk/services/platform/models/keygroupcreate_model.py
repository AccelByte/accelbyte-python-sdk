# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class KeyGroupCreate:
    """A DTO object for creating KeyGroup API call."""

    description: str | None = None
    """The description of the KeyGroup, max length is 1024 characters"""
    name: str
    """The name of the KeyGroup, a-z0-9_ 120 max length"""
    status: str | None = None
    """The status of the KeyGroup, default ACTIVE"""
    tags: list[str] | None = None
    """The tags of the KeyGroup"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "KeyGroupCreate":
        return cls(
            description=d.get("description"),
            name=d.get("name"),
            status=d.get("status"),
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.name is not None:
            out["name"] = self.name
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
        return out
