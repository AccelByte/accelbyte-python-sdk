# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDictionaryGroup:
    """A group of profanity dictionary entries sharing a common word type."""

    count: int
    """Number of dictionary entries in this group."""
    name: str
    """Name of the word-type group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryGroup":
        return cls(
            count=d.get("count"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.name is not None:
            out["name"] = self.name
        return out
