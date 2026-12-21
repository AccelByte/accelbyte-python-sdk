# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelrolev4response_model import ModelRoleV4Response
from .accountcommonpagination_model import AccountcommonPagination


@dataclass(kw_only=True)
class ModelListRoleV4Response:
    """Paginated list of roles."""

    data: list[ModelRoleV4Response]
    """List of role entries."""
    paging: AccountcommonPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelListRoleV4Response":
        return cls(
            data=[ModelRoleV4Response.from_dict(x) for x in d.get("data") or []],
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
