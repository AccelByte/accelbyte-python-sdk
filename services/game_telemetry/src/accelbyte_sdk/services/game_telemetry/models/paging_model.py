# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Paging:
    """Cursor links for navigating paginated results."""

    next_: str | None = None
    """URL to the next page of results. Empty when there are no further pages."""
    previous: str | None = None
    """URL to the previous page of results. Empty when on the first page."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Paging":
        return cls(
            next_=d.get("next"),
            previous=d.get("previous"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.next_ is not None:
            out["next"] = self.next_
        if self.previous is not None:
            out["previous"] = self.previous
        return out
