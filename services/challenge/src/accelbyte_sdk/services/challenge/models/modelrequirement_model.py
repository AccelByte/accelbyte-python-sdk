# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelpredicate_model import ModelPredicate


@dataclass(kw_only=True)
class ModelRequirement:
    """A group of predicates within a goal. The group's operator determines how predicates combine."""

    operator: str
    """Logical operator applied to the predicates. Valid values: AND, OR."""
    predicates: list[ModelPredicate]
    """List of measurable requirements tracked for this group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRequirement":
        return cls(
            operator=d.get("operator"),
            predicates=[ModelPredicate.from_dict(x) for x in d.get("predicates") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.operator is not None:
            out["operator"] = self.operator
        if self.predicates is not None:
            out["predicates"] = [x.to_dict() for x in self.predicates]
        return out
