# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelLoginAllowlistResponse:
    """Current login allowlist configuration for the namespace."""

    active: bool
    """Whether the login allowlist is currently enabled."""
    namespace: str
    """Namespace the allowlist configuration belongs to."""
    role_ids: list[str]
    """Role IDs permitted to log in when the allowlist is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelLoginAllowlistResponse":
        return cls(
            active=d.get("active"),
            namespace=d.get("namespace"),
            role_ids=d.get("roleIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.role_ids is not None:
            out["roleIds"] = self.role_ids
        return out
