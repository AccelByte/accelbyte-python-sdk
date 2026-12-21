# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelitemreference_model import ModelItemReference


@dataclass(kw_only=True)
class ModelItemReferenceResponse:
    """Response containing the list of challenge goal references for an ecommerce item."""

    references: list[ModelItemReference]
    """Challenge goal references that use the queried item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelItemReferenceResponse":
        return cls(
            references=[
                ModelItemReference.from_dict(x) for x in d.get("references") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.references is not None:
            out["references"] = [x.to_dict() for x in self.references]
        return out
