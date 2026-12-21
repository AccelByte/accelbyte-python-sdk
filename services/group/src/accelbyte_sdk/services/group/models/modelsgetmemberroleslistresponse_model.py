# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsmemberroleresponse_model import ModelsMemberRoleResponse
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class ModelsGetMemberRolesListResponse:
    """Paginated list of member roles."""

    data: list[ModelsMemberRoleResponse]
    """List of member role details for the current page."""
    paging: ModelsPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetMemberRolesListResponse":
        return cls(
            data=[ModelsMemberRoleResponse.from_dict(x) for x in d.get("data") or []],
            paging=ModelsPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
