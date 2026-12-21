# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgrouprulegroupcustomrule_model import ModelsGroupRuleGroupCustomRule
from .modelsrule_model import ModelsRule


@dataclass(kw_only=True)
class ModelsGroupRule:
    """Rule set for a group, combining custom rules and predefined configuration rules."""

    group_custom_rule: Any
    group_predefined_rules: list[ModelsRule]
    """List of predefined rules inherited from the group configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGroupRule":
        return cls(
            group_custom_rule=ModelsGroupRuleGroupCustomRule.from_dict(
                d.get("groupCustomRule")
            ),
            group_predefined_rules=[
                ModelsRule.from_dict(x) for x in d.get("groupPredefinedRules") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_custom_rule is not None:
            out["groupCustomRule"] = (
                self.group_custom_rule.to_dict()
                if hasattr(self.group_custom_rule, "to_dict")
                else self.group_custom_rule
            )
        if self.group_predefined_rules is not None:
            out["groupPredefinedRules"] = [
                x.to_dict() for x in self.group_predefined_rules
            ]
        return out
