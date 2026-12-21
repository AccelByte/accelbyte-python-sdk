# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCreateGroupRequest:
    """Details for creating a content group, specifying its name and member content IDs."""

    contents: list[str]
    """List of content entries to include in the group."""
    name: str
    """Display name of the content group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateGroupRequest":
        return cls(
            contents=d.get("contents", []),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.contents is not None:
            out["contents"] = self.contents
        if self.name is not None:
            out["name"] = self.name
        return out
