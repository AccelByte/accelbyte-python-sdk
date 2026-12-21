# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .availablecomparison_model import AvailableComparison


@dataclass(kw_only=True)
class AvailablePredicate:
    """Predicate type with the comparisons and value types available for condition evaluation."""

    available_comparisons: list[AvailableComparison] | None = None
    """Available comparison list"""
    predicate_type: str | None = None
    """Available predicate type"""
    show_any_of: bool | None = None
    """Whether show any of on config page"""
    value_type: str | None = None
    """Predicate value type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AvailablePredicate":
        return cls(
            available_comparisons=[
                AvailableComparison.from_dict(x)
                for x in d.get("availableComparisons") or []
            ],
            predicate_type=d.get("predicateType"),
            show_any_of=d.get("showAnyOf"),
            value_type=d.get("valueType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.available_comparisons is not None:
            out["availableComparisons"] = [
                x.to_dict() for x in self.available_comparisons
            ]
        if self.predicate_type is not None:
            out["predicateType"] = self.predicate_type
        if self.show_any_of is not None:
            out["showAnyOf"] = self.show_any_of
        if self.value_type is not None:
            out["valueType"] = self.value_type
        return out
