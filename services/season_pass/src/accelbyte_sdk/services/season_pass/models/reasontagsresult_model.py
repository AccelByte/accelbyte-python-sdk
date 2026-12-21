# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ReasonTagsResult:
    """A DTO object for reason tags."""

    tags: list[str]
    """List of reason tags associated with the season pass."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ReasonTagsResult":
        return cls(
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.tags is not None:
            out["tags"] = self.tags
        return out
