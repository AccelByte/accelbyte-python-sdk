# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserrolesv4response_model import ModelUserRolesV4Response
from .accountcommonpagination_model import AccountcommonPagination


@dataclass(kw_only=True)
class ModelListUserRolesV4Response:
    """Paginated list of roles assigned to a user."""

    data: list[ModelUserRolesV4Response]
    """List of user role records."""
    paging: AccountcommonPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelListUserRolesV4Response":
        return cls(
            data=[ModelUserRolesV4Response.from_dict(x) for x in d.get("data") or []],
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
