# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonquerycursor_model import AccountcommonQueryCursor
from .modelcursorgetuserresponsedata_model import ModelCursorGetUserResponseData


@dataclass(kw_only=True)
class ModelCursorGetUserResponse:
    """Paginated user list with cursor for continued retrieval."""

    cursor: AccountcommonQueryCursor
    data: list[Any]
    """List of user entries in this page."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCursorGetUserResponse":
        return cls(
            cursor=AccountcommonQueryCursor.from_dict(d["cursor"])
            if d.get("cursor")
            else None,
            data=[
                ModelCursorGetUserResponseData.from_dict(x) for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cursor is not None:
            out["cursor"] = self.cursor.to_dict()
        if self.data is not None:
            out["data"] = [
                x.to_dict() if hasattr(x, "to_dict") else x for x in self.data
            ]
        return out
