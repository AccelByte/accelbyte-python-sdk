# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelTagDetail:
    """Details of a user tag."""

    id_: str
    """Unique identifier for the tag."""
    tag_name: str | None = None
    """Name of the tag."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTagDetail":
        return cls(
            id_=d.get("id"),
            tag_name=d.get("tagName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.tag_name is not None:
            out["tagName"] = self.tag_name
        return out
