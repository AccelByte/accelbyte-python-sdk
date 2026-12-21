# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelpermission_model import ApimodelPermission


@dataclass(kw_only=True)
class ApimodelEndpoint:
    operation_id: str
    permission: ApimodelPermission | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelEndpoint":
        return cls(
            operation_id=d.get("operationId"),
            permission=ApimodelPermission.from_dict(d["permission"])
            if d.get("permission")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.operation_id is not None:
            out["operationId"] = self.operation_id
        if self.permission is not None:
            out["permission"] = self.permission.to_dict()
        return out
