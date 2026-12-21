# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .itemreference_model import ItemReference


@dataclass(kw_only=True)
class ModuleReference:
    """Reference to a specific module and its associated items within a loot box or bundle configuration."""

    module: str | None = None
    """Name or identifier of the referenced module."""
    references: list[ItemReference] | None = None
    """List of item references belonging to this module."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModuleReference":
        return cls(
            module=d.get("module"),
            references=[ItemReference.from_dict(x) for x in d.get("references") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.module is not None:
            out["module"] = self.module
        if self.references is not None:
            out["references"] = [x.to_dict() for x in self.references]
        return out
