# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPagination:
    """Pagination cursor links for navigating a paginated result set."""

    first: str
    """URL of the first page."""
    last: str
    """URL of the last page."""
    next_: str
    """URL of the next page. Empty when on the last page."""
    previous: str
    """URL of the previous page. Empty when on the first page."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPagination":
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
