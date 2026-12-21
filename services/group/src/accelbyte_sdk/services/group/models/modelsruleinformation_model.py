# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsRuleInformation:
    """Rule criterion specifying an attribute, comparison operator, and threshold value."""

    rule_attribute: str
    """Name of the attribute to evaluate, such as a stat or progression field."""
    rule_criteria: str
    """Comparison operator for evaluating the attribute. Valid values: EQUAL, MAXIMUM, MINIMUM."""
    rule_value: float
    """Attribute comparison threshold."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsRuleInformation":
        return cls(
            rule_attribute=d.get("ruleAttribute"),
            rule_criteria=d.get("ruleCriteria"),
            rule_value=d.get("ruleValue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.rule_attribute is not None:
            out["ruleAttribute"] = self.rule_attribute
        if self.rule_criteria is not None:
            out["ruleCriteria"] = self.rule_criteria
        if self.rule_value is not None:
            out["ruleValue"] = self.rule_value
        return out
