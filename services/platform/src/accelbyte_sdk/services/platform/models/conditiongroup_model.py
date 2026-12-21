# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .predicate_model import Predicate


@dataclass(kw_only=True)
class ConditionGroup:
    """Group of predicates that combine with a logical operator to form a purchase condition."""

    operator: str | None = None
    """Predicate operator, default is and"""
    predicates: list[Predicate] | None = None
    """Predicate list"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ConditionGroup":
        return cls(
            operator=d.get("operator"),
            predicates=[Predicate.from_dict(x) for x in d.get("predicates") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.operator is not None:
            out["operator"] = self.operator
        if self.predicates is not None:
            out["predicates"] = [x.to_dict() for x in self.predicates]
        return out
