# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Predicate:
    """Condition evaluated against a user's state, such as entitlements or season progress."""

    any_of: int | None = None
    """AnyOf, only available if comparison is includes or excludes"""
    code: str | None = None
    """Entitlement item code used in the predicate comparison."""
    comparison: str | None = None
    """Comparison operator used to evaluate the predicate."""
    name: str | None = None
    """Predicate name"""
    predicate_type: str | None = None
    """Type of predicate that determines which user state to evaluate."""
    value: str | None = None
    """Comparison value for season tier predicate types."""
    values: list[str] | None = None
    """Comparison values for entitlement or statistic predicate types."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Predicate":
        return cls(
            any_of=d.get("anyOf"),
            code=d.get("code"),
            comparison=d.get("comparison"),
            name=d.get("name"),
            predicate_type=d.get("predicateType"),
            value=d.get("value"),
            values=d.get("values", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.any_of is not None:
            out["anyOf"] = self.any_of
        if self.code is not None:
            out["code"] = self.code
        if self.comparison is not None:
            out["comparison"] = self.comparison
        if self.name is not None:
            out["name"] = self.name
        if self.predicate_type is not None:
            out["predicateType"] = self.predicate_type
        if self.value is not None:
            out["value"] = self.value
        if self.values is not None:
            out["values"] = self.values
        return out
