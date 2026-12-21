# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgroupruleresponsev1groupcustomrule_model import (
    ModelsGroupRuleResponseV1GroupCustomRule,
)
from .modelsruleresponse_model import ModelsRuleResponse


@dataclass(kw_only=True)
class ModelsGroupRuleResponse:
    """Rule set returned in a group response, including custom and predefined rules."""

    group_custom_rule: Any
    group_predefined_rules: list[ModelsRuleResponse]
    """List of predefined rules included in the group response."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGroupRuleResponse":
        return cls(
            group_custom_rule=ModelsGroupRuleResponseV1GroupCustomRule.from_dict(
                d.get("groupCustomRule")
            ),
            group_predefined_rules=[
                ModelsRuleResponse.from_dict(x)
                for x in d.get("groupPredefinedRules") or []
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
