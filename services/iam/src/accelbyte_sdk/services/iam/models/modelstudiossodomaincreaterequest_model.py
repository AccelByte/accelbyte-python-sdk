# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelStudioSSODomainCreateRequest:
    domain: str
    """Verified domain of the studio, e.g. example.com."""
    platform_id: str
    """Platform ID to set up SSO for."""
    role_id: str
    """Default role ID given to a person who joins the studio through SSO: Studio Admin, Game Admin or View Only. Empty means no role."""
    role_namespaces: list[str]
    """Game namespaces of the studio the default role applies to, required for Game Admin and View Only. Studio Admin always applies to the studio namespace and {studio}-, so the field can be empty or hold only those. Must be empty when roleId is empty."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelStudioSSODomainCreateRequest":
        return cls(
            domain=d.get("domain"),
            platform_id=d.get("platformId"),
            role_id=d.get("roleId"),
            role_namespaces=d.get("roleNamespaces", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.domain is not None:
            out["domain"] = self.domain
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.role_namespaces is not None:
            out["roleNamespaces"] = self.role_namespaces
        return out
