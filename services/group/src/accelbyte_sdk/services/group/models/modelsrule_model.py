# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsruleinformation_model import ModelsRuleInformation


@dataclass(kw_only=True)
class ModelsRule:
    """Rule for a group configuration, specifying which action it applies to and its evaluation criteria."""

    allowed_action: str
    """Action this rule applies to. Valid values: createGroup, joinGroup."""
    rule_detail: list[ModelsRuleInformation]
    """List of criteria that define this rule."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsRule":
        return cls(
            allowed_action=d.get("allowedAction"),
            rule_detail=[
                ModelsRuleInformation.from_dict(x) for x in d.get("ruleDetail") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_action is not None:
            out["allowedAction"] = self.allowed_action
        if self.rule_detail is not None:
            out["ruleDetail"] = [x.to_dict() for x in self.rule_detail]
        return out
