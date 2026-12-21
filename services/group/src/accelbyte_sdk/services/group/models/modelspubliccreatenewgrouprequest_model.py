# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgrouprule_model import ModelsGroupRule


@dataclass(kw_only=True)
class ModelsPublicCreateNewGroupRequest:
    """Request body for creating a new group."""

    configuration_code: str
    """Code identifying the configuration template to use for this group."""
    custom_attributes: dict[str, Any]
    """Custom key-value attributes to store additional group metadata."""
    group_description: str
    """Human-readable description of the group."""
    group_icon: str
    """URL or path to the group's icon image."""
    group_max_member: int
    """Maximum number of members the group can have."""
    group_name: str
    """Display name of the group."""
    group_region: str
    """Region where the group will operate."""
    group_rules: ModelsGroupRule
    group_type: str
    """Access type of the group. Valid values: OPEN, PRIVATE, PUBLIC."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPublicCreateNewGroupRequest":
        return cls(
            configuration_code=d.get("configurationCode"),
            custom_attributes=d.get("customAttributes"),
            group_description=d.get("groupDescription"),
            group_icon=d.get("groupIcon"),
            group_max_member=d.get("groupMaxMember"),
            group_name=d.get("groupName"),
            group_region=d.get("groupRegion"),
            group_rules=ModelsGroupRule.from_dict(d["groupRules"])
            if d.get("groupRules")
            else None,
            group_type=d.get("groupType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.configuration_code is not None:
            out["configurationCode"] = self.configuration_code
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.group_description is not None:
            out["groupDescription"] = self.group_description
        if self.group_icon is not None:
            out["groupIcon"] = self.group_icon
        if self.group_max_member is not None:
            out["groupMaxMember"] = self.group_max_member
        if self.group_name is not None:
            out["groupName"] = self.group_name
        if self.group_region is not None:
            out["groupRegion"] = self.group_region
        if self.group_rules is not None:
            out["groupRules"] = self.group_rules.to_dict()
        if self.group_type is not None:
            out["groupType"] = self.group_type
        return out
