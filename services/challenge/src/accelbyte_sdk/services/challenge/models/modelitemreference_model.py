# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelchallengereference_model import ModelChallengeReference


@dataclass(kw_only=True)
class ModelItemReference:
    """Ecommerce item and its associated challenge goal references."""

    module: str
    """The module or service that owns the item reference."""
    references: list[ModelChallengeReference]
    """Challenge goal references that use this item as a reward."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelItemReference":
        return cls(
            module=d.get("module"),
            references=[
                ModelChallengeReference.from_dict(x) for x in d.get("references") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.module is not None:
            out["module"] = self.module
        if self.references is not None:
            out["references"] = [x.to_dict() for x in self.references]
        return out
