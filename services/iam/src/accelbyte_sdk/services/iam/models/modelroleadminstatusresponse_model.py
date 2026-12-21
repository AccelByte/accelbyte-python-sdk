# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRoleAdminStatusResponse:
    """Indicates whether a role has admin privileges."""

    admin_role: bool
    """Whether the role grants admin privileges."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleAdminStatusResponse":
        return cls(
            admin_role=d.get("adminRole"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.admin_role is not None:
            out["adminRole"] = self.admin_role
        return out
