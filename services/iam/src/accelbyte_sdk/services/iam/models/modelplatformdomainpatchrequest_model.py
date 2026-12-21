# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonssoconfigpatchreq_model import AccountcommonSSOConfigPatchReq


@dataclass(kw_only=True)
class ModelPlatformDomainPatchRequest:
    """Request to partially update a platform SSO domain configuration."""

    affected_client_i_ds: list[str] | None = None
    """OAuth client IDs affected by this domain configuration."""
    assigned_namespaces: list[str] | None = None
    """Namespaces assigned to this domain."""
    domain: str
    """Domain name to update."""
    role_id: str | None = None
    """IAM role ID."""
    sso_cfg: AccountcommonSSOConfigPatchReq | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformDomainPatchRequest":
        return cls(
            affected_client_i_ds=d.get("affectedClientIDs", []),
            assigned_namespaces=d.get("assignedNamespaces", []),
            domain=d.get("domain"),
            role_id=d.get("roleId"),
            sso_cfg=AccountcommonSSOConfigPatchReq.from_dict(d["ssoCfg"])
            if d.get("ssoCfg")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.affected_client_i_ds is not None:
            out["affectedClientIDs"] = self.affected_client_i_ds
        if self.assigned_namespaces is not None:
            out["assignedNamespaces"] = self.assigned_namespaces
        if self.domain is not None:
            out["domain"] = self.domain
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.sso_cfg is not None:
            out["ssoCfg"] = self.sso_cfg.to_dict()
        return out
