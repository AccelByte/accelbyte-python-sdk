# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .itemreference_model import ItemReference


@dataclass(kw_only=True)
class ItemReferenceInfo:
    """A DTO object for item references info."""

    references: list[ItemReference] | None = None
    """List of item references within this group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemReferenceInfo":
        return cls(
            references=[ItemReference.from_dict(x) for x in d.get("references") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.references is not None:
            out["references"] = [x.to_dict() for x in self.references]
        return out
