# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaginationPaginationInfo:
    """Cursor-based pagination metadata for list responses."""

    first: str
    """Cursor or link used to fetch the first page."""
    last: str
    """Cursor or link used to fetch the last page."""
    next_: str
    """Cursor or link used to fetch the next page."""
    previous: str
    """Cursor or link used to fetch the previous page."""
    total: int
    """Total number of items available across all pages."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaginationPaginationInfo":
        return cls(
            first=d.get("first"),
            last=d.get("last"),
            next_=d.get("next"),
            previous=d.get("previous"),
            total=d.get("total"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.first is not None:
            out["first"] = self.first
        if self.last is not None:
            out["last"] = self.last
        if self.next_ is not None:
            out["next"] = self.next_
        if self.previous is not None:
            out["previous"] = self.previous
        if self.total is not None:
            out["total"] = self.total
        return out
