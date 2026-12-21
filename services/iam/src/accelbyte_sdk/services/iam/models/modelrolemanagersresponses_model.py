# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonrolemanager_model import AccountcommonRoleManager
from .accountcommonpagination_model import AccountcommonPagination


@dataclass(kw_only=True)
class ModelRoleManagersResponses:
    """Paginated list of managers assigned to a role."""

    data: list[AccountcommonRoleManager]
    """Role manager entries."""
    paging: AccountcommonPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleManagersResponses":
        return cls(
            data=[AccountcommonRoleManager.from_dict(x) for x in d.get("data") or []],
            paging=AccountcommonPagination.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
