# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserExpGrant:
    """A DTO object for granting user exp."""

    exp: int | None = None
    """Exp to grant"""
    source: str | None = None
    """Source of the EXP grant. Valid values: PAID_FOR, SWEAT."""
    tags: list[str] | None = None
    """Optional tags to associate with this EXP grant for tracking purposes."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserExpGrant":
        return cls(
            exp=d.get("exp"),
            source=d.get("source"),
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.exp is not None:
            out["exp"] = self.exp
        if self.source is not None:
            out["source"] = self.source
        if self.tags is not None:
            out["tags"] = self.tags
        return out
