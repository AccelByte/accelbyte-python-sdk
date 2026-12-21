# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsDeleteBulkPartySessionRequest:
    """Request to delete party sessions in bulk."""

    ids: list[str]
    """List of party session IDs to delete."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsDeleteBulkPartySessionRequest":
        return cls(
            ids=d.get("ids", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ids is not None:
            out["ids"] = self.ids
        return out
