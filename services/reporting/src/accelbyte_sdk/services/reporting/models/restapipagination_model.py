# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiPagination:
    """Pagination cursor links for navigating through paginated results."""

    first: str
    """Cursor for the first page."""
    last: str
    """Cursor for the last page."""
    next_: str
    """Cursor for the next page."""
    previous: str
    """Cursor for the previous page."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiPagination":
        return cls(
            first=d.get("first"),
            last=d.get("last"),
            next_=d.get("next"),
            previous=d.get("previous"),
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
        return out
