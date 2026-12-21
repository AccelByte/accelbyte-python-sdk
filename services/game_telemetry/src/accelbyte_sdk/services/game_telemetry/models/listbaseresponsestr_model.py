# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ListBaseResponseStr:
    """Paginated list response wrapping a collection of string values."""

    data: list[str]
    """List of string items returned in this response."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ListBaseResponseStr":
        return cls(
            data=d.get("data", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        return out
