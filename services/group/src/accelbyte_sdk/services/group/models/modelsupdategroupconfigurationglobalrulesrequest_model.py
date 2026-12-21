# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsruleinformation_model import ModelsRuleInformation


@dataclass(kw_only=True)
class ModelsUpdateGroupConfigurationGlobalRulesRequest:
    """Request body for updating the global rules of a group configuration."""

    rule_detail: list[ModelsRuleInformation]
    """Updated list of rule criteria for the global rule."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsUpdateGroupConfigurationGlobalRulesRequest":
        return cls(
            rule_detail=[
                ModelsRuleInformation.from_dict(x) for x in d.get("ruleDetail") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.rule_detail is not None:
            out["ruleDetail"] = [x.to_dict() for x in self.rule_detail]
        return out
