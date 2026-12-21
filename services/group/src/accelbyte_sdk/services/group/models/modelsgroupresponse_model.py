# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgroupmember_model import ModelsGroupMember
from .modelsgroupruleresponse_model import ModelsGroupRuleResponse


@dataclass(kw_only=True)
class ModelsGroupResponse:
    """Full group details including configuration, members, and rule settings."""

    configuration_code: str
    """Code identifying the configuration template used for this group."""
    created_at: str
    """Timestamp of group creation. Format: ISO 8601 (RFC 3339)."""
    custom_attributes: dict[str, Any]
    """Custom key-value attributes the group admin defines to store additional group metadata."""
    group_description: str
    """Human-readable description of the group."""
    group_icon: str
    """URL or path to the group's icon image."""
    group_id: str
    """Unique identifier for the group."""
    group_max_member: int
    """Maximum number of members the group can have."""
    group_members: list[ModelsGroupMember]
    """List of users currently in the group."""
    group_name: str
    """Display name of the group."""
    group_region: str
    """Region where the group operates."""
    group_rules: ModelsGroupRuleResponse
    group_type: str
    """Access type of the group. Valid values: OPEN, PRIVATE, PUBLIC."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGroupResponse":
        return cls(
            configuration_code=d.get("configurationCode"),
            created_at=d.get("createdAt"),
            custom_attributes=d.get("customAttributes"),
            group_description=d.get("groupDescription"),
            group_icon=d.get("groupIcon"),
            group_id=d.get("groupId"),
            group_max_member=d.get("groupMaxMember"),
            group_members=[
                ModelsGroupMember.from_dict(x) for x in d.get("groupMembers") or []
            ],
            group_name=d.get("groupName"),
            group_region=d.get("groupRegion"),
            group_rules=ModelsGroupRuleResponse.from_dict(d["groupRules"])
            if d.get("groupRules")
            else None,
            group_type=d.get("groupType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.configuration_code is not None:
            out["configurationCode"] = self.configuration_code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.group_description is not None:
            out["groupDescription"] = self.group_description
        if self.group_icon is not None:
            out["groupIcon"] = self.group_icon
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.group_max_member is not None:
            out["groupMaxMember"] = self.group_max_member
        if self.group_members is not None:
            out["groupMembers"] = [x.to_dict() for x in self.group_members]
        if self.group_name is not None:
            out["groupName"] = self.group_name
        if self.group_region is not None:
            out["groupRegion"] = self.group_region
        if self.group_rules is not None:
            out["groupRules"] = self.group_rules.to_dict()
        if self.group_type is not None:
            out["groupType"] = self.group_type
        return out
