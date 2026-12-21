# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelPaginationResponse:
    """Pagination cursor links for navigating result pages."""

    first: str | None = None
    """Cursor for the first page."""
    last: str | None = None
    """Cursor for the last page."""
    next_: str | None = None
    """Cursor for the next page."""
    previous: str | None = None
    """Cursor for the previous page."""
    total_data: int
    """Total number of items across all pages."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelPaginationResponse":
        return cls(
            first=d.get("first"),
            last=d.get("last"),
            next_=d.get("next"),
            previous=d.get("previous"),
            total_data=d.get("totalData"),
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
        if self.total_data is not None:
            out["totalData"] = self.total_data
        return out
