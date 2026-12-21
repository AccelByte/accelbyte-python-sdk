# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ImportStoreViewInfo:
    """Store view reference within an import operation."""

    name: str | None = None
    """Display name of the store view."""
    view_id: str | None = None
    """Unique identifier for this store view."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreViewInfo":
        return cls(
            name=d.get("name"),
            view_id=d.get("viewId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.name is not None:
            out["name"] = self.name
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
