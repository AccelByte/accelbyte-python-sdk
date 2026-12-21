# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonRoleMember:
    """User assigned to a role."""

    display_name: str
    """Display name of the member."""
    namespace: str
    """Namespace this member belongs to."""
    user_id: str
    """AccelByte user ID of the member."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonRoleMember":
        return cls(
            display_name=d.get("displayName"),
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
