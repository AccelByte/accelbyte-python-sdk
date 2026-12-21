# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsPaging:
    """Pagination links describing how to navigate between result pages."""

    first: str
    """Link or cursor reference for the first page of results."""
    last: str
    """Link or cursor reference for the last page of results."""
    next_: str
    """Link or cursor reference for the next page of results, if available."""
    previous: str
    """Link or cursor reference for the previous page of results, if available."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPaging":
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
