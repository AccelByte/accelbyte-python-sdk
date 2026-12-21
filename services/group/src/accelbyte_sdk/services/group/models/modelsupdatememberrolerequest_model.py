# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateMemberRoleRequest:
    """Request body for renaming a member role."""

    member_role_name: str
    """Updated display name for the member role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateMemberRoleRequest":
        return cls(
            member_role_name=d.get("memberRoleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.member_role_name is not None:
            out["memberRoleName"] = self.member_role_name
        return out
