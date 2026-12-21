# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainpermission_model import DomainPermission


@dataclass(kw_only=True)
class DomainEndpoint:
    method: str
    operation_id: str
    path: str
    permission: DomainPermission | None = None
    require_authentication: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainEndpoint":
        return cls(
            method=d.get("method"),
            operation_id=d.get("operationId"),
            path=d.get("path"),
            permission=DomainPermission.from_dict(d["permission"])
            if d.get("permission")
            else None,
            require_authentication=d.get("requireAuthentication"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.method is not None:
            out["method"] = self.method
        if self.operation_id is not None:
            out["operationId"] = self.operation_id
        if self.path is not None:
            out["path"] = self.path
        if self.permission is not None:
            out["permission"] = self.permission.to_dict()
        if self.require_authentication is not None:
            out["requireAuthentication"] = self.require_authentication
        return out
