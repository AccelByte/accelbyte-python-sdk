# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformDomainDeleteRequest:
    """Request to remove a domain from a platform SSO configuration."""

    domain: str
    """Domain name to remove."""
    sso_groups: list[str]
    """SSO groups associated with the domain to remove."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformDomainDeleteRequest":
        return cls(
            domain=d.get("domain"),
            sso_groups=d.get("ssoGroups", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.domain is not None:
            out["domain"] = self.domain
        if self.sso_groups is not None:
            out["ssoGroups"] = self.sso_groups
        return out
