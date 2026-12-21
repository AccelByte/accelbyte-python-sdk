# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsruleresponse_model import ModelsRuleResponse


@dataclass(kw_only=True)
class ModelsGetGroupConfigurationResponse:
    """Group configuration details including rules, member roles, and membership settings."""

    allow_multiple: bool
    """Whether users can join multiple groups using this configuration."""
    configuration_code: str
    """Short code that uniquely identifies this group configuration template."""
    description: str
    """Human-readable description of this group configuration."""
    global_rules: list[ModelsRuleResponse]
    """List of global rules applied to all groups using this configuration."""
    group_admin_role_id: str
    """Unique identifier for the member role assigned to group administrators."""
    group_max_member: int
    """Maximum number of members a group can have when using this configuration."""
    group_member_role_id: str
    """Unique identifier for the default role assigned to new group members."""
    name: str
    """Display name for this group configuration template."""
    namespace: str
    """Namespace the group configuration belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetGroupConfigurationResponse":
        return cls(
            allow_multiple=d.get("allowMultiple"),
            configuration_code=d.get("configurationCode"),
            description=d.get("description"),
            global_rules=[
                ModelsRuleResponse.from_dict(x) for x in d.get("globalRules") or []
            ],
            group_admin_role_id=d.get("groupAdminRoleId"),
            group_max_member=d.get("groupMaxMember"),
            group_member_role_id=d.get("groupMemberRoleId"),
            name=d.get("name"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allow_multiple is not None:
            out["allowMultiple"] = self.allow_multiple
        if self.configuration_code is not None:
            out["configurationCode"] = self.configuration_code
        if self.description is not None:
            out["description"] = self.description
        if self.global_rules is not None:
            out["globalRules"] = [x.to_dict() for x in self.global_rules]
        if self.group_admin_role_id is not None:
            out["groupAdminRoleId"] = self.group_admin_role_id
        if self.group_max_member is not None:
            out["groupMaxMember"] = self.group_max_member
        if self.group_member_role_id is not None:
            out["groupMemberRoleId"] = self.group_member_role_id
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
