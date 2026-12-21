# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .conditiongroup_model import ConditionGroup


@dataclass(kw_only=True)
class PurchaseCondition:
    """Purchase condition that must be met before a user can buy an item."""

    condition_groups: list[ConditionGroup] | None = None
    """Condition groups, the operator for condition group is 'or'"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PurchaseCondition":
        return cls(
            condition_groups=[
                ConditionGroup.from_dict(x) for x in d.get("conditionGroups") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.condition_groups is not None:
            out["conditionGroups"] = [x.to_dict() for x in self.condition_groups]
        return out
