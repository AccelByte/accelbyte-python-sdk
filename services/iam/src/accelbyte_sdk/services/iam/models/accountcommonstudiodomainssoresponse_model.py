# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonStudioDomainSSOResponse:
    platform_id: str
    """Platform ID of the SSO setting."""
    role_id: str
    """Default role ID given to a person who joins the studio through SSO. Empty means no role."""
    role_namespaces: list[str]
    """Namespaces the default role applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonStudioDomainSSOResponse":
        return cls(
            platform_id=d.get("platformId"),
            role_id=d.get("roleId"),
            role_namespaces=d.get("roleNamespaces", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.role_namespaces is not None:
            out["roleNamespaces"] = self.role_namespaces
        return out
