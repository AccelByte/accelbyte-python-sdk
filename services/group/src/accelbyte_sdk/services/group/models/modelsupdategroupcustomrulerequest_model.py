# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateGroupCustomRuleRequest:
    """Request body for updating the custom rule of a group."""

    group_custom_rule: dict[str, Any]
    """Updated custom rule data for the group, stored as a free-form JSON object."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateGroupCustomRuleRequest":
        return cls(
            group_custom_rule=d.get("groupCustomRule"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_custom_rule is not None:
            out["groupCustomRule"] = self.group_custom_rule
        return out
