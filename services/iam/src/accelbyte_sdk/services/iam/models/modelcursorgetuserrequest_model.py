# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonquerycursor_model import AccountcommonQueryCursor


@dataclass(kw_only=True)
class ModelCursorGetUserRequest:
    """Cursor-based request for retrieving a page of users."""

    cursor: AccountcommonQueryCursor | None = None
    fields: list[str] | None = None
    """Selected field"""
    limit: int
    """Limit, 1~2000"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCursorGetUserRequest":
        return cls(
            cursor=AccountcommonQueryCursor.from_dict(d["cursor"])
            if d.get("cursor")
            else None,
            fields=d.get("fields", []),
            limit=d.get("limit"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cursor is not None:
            out["cursor"] = self.cursor.to_dict()
        if self.fields is not None:
            out["fields"] = self.fields
        if self.limit is not None:
            out["limit"] = self.limit
        return out
