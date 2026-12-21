# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .featurereference_model import FeatureReference


@dataclass(kw_only=True)
class ItemDependency:
    """Dependency references for a store item, linking it to other items it depends on."""

    references: list[FeatureReference] | None = None
    """List of item IDs this item depends on."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemDependency":
        return cls(
            references=[
                FeatureReference.from_dict(x) for x in d.get("references") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.references is not None:
            out["references"] = [x.to_dict() for x in self.references]
        return out
