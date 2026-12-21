# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonStudioSSODomainResponse:
    created_at: str
    """Time the setting was created."""
    domain: str
    """Verified domain of the studio."""
    platform_id: str
    """Platform ID of the SSO setting."""
    role_id: str
    """Default role ID given to a person who joins the studio through SSO. Empty means no role."""
    role_namespaces: list[str]
    """Namespaces the default role applies to."""
    updated_at: str
    """Time the setting was last updated."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonStudioSSODomainResponse":
        return cls(
            created_at=d.get("createdAt"),
            domain=d.get("domain"),
            platform_id=d.get("platformId"),
            role_id=d.get("roleId"),
            role_namespaces=d.get("roleNamespaces", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.domain is not None:
            out["domain"] = self.domain
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.role_namespaces is not None:
            out["roleNamespaces"] = self.role_namespaces
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
