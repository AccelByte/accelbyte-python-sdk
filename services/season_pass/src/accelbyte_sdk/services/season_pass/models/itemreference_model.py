# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ItemReference:
    """A DTO object for item references."""

    module: str | None = None
    """Module or feature area the item belongs to."""
    references: list[dict[str, Any]] | None = None
    """List of item references within the module."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemReference":
        return cls(
            module=d.get("module"),
            references=d.get("references", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.module is not None:
            out["module"] = self.module
        if self.references is not None:
            out["references"] = self.references
        return out
