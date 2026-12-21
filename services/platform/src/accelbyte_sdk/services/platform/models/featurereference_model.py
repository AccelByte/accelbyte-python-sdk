# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modulereference_model import ModuleReference


@dataclass(kw_only=True)
class FeatureReference:
    """Feature flag name and the items that reference it."""

    feature: str | None = None
    """Feature flag name."""
    references: list[ModuleReference] | None = None
    """List of items referencing this feature flag."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FeatureReference":
        return cls(
            feature=d.get("feature"),
            references=[
                ModuleReference.from_dict(x) for x in d.get("references") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.feature is not None:
            out["feature"] = self.feature
        if self.references is not None:
            out["references"] = [x.to_dict() for x in self.references]
        return out
