# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonPaginationV1:
    """Pagination cursor URLs for navigating result pages."""

    first: str
    """URL for the first page of results."""
    last: str
    """URL for the last page of results."""
    next_: str
    """URL for the next page of results."""
    previous: str
    """URL for the previous page of results."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonPaginationV1":
        return cls(
            first=d.get("First"),
            last=d.get("Last"),
            next_=d.get("Next"),
            previous=d.get("Previous"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.first is not None:
            out["First"] = self.first
        if self.last is not None:
            out["Last"] = self.last
        if self.next_ is not None:
            out["Next"] = self.next_
        if self.previous is not None:
            out["Previous"] = self.previous
        return out
