# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNamespaceRoleRequest:
    """Request to assign a role scoped to a specific namespace."""

    namespace: str
    """Required"""
    role_id: str
    """IAM role ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNamespaceRoleRequest":
        return cls(
            namespace=d.get("namespace"),
            role_id=d.get("roleId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.role_id is not None:
            out["roleId"] = self.role_id
        return out
