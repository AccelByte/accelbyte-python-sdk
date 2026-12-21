# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIPagingInfo:
    """Pagination metadata for list responses."""

    current_page: int
    """Current page number in the result set."""
    has_next: bool
    """Whether another page exists after the current page."""
    has_pages: bool
    """Whether the result set spans more than one page."""
    has_prev: bool
    """Whether a page exists before the current page."""
    next_: str
    """Cursor or link used to fetch the next page."""
    page_nums: list[int]
    """Page numbers available for navigation."""
    previous: str
    """Cursor or link used to fetch the previous page."""
    total: int
    """Total number of items available across all pages."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIPagingInfo":
        return cls(
            current_page=d.get("currentPage"),
            has_next=d.get("hasNext"),
            has_pages=d.get("hasPages"),
            has_prev=d.get("hasPrev"),
            next_=d.get("next"),
            page_nums=d.get("pageNums", []),
            previous=d.get("previous"),
            total=d.get("total"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_page is not None:
            out["currentPage"] = self.current_page
        if self.has_next is not None:
            out["hasNext"] = self.has_next
        if self.has_pages is not None:
            out["hasPages"] = self.has_pages
        if self.has_prev is not None:
            out["hasPrev"] = self.has_prev
        if self.next_ is not None:
            out["next"] = self.next_
        if self.page_nums is not None:
            out["pageNums"] = self.page_nums
        if self.previous is not None:
            out["previous"] = self.previous
        if self.total is not None:
            out["total"] = self.total
        return out
