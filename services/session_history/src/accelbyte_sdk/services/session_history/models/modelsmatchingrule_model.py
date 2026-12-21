# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMatchingRule:
    """A single matching rule that defines how the matchmaker compares player attributes to find compatible opponents."""

    attribute: str
    """Player attribute name used in this rule, such as a skill rating or region."""
    criteria: str
    """Comparison operator applied to the attribute, such as 'distance' or 'equal'."""
    reference: float
    """Reference value used as the threshold or target for the comparison."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMatchingRule":
        return cls(
            attribute=d.get("attribute"),
            criteria=d.get("criteria"),
            reference=d.get("reference"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attribute is not None:
            out["attribute"] = self.attribute
        if self.criteria is not None:
            out["criteria"] = self.criteria
        if self.reference is not None:
            out["reference"] = self.reference
        return out
