# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsCreateItemTypeReq:
    """Request body for creating an item type."""

    name: str
    """Unique name of the item type to create."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsCreateItemTypeReq":
        return cls(
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        return out
