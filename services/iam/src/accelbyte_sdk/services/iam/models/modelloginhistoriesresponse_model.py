# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserloginhistoryresponse_model import ModelUserLoginHistoryResponse
from .accountcommonpaginationv1_model import AccountcommonPaginationV1


@dataclass(kw_only=True)
class ModelLoginHistoriesResponse:
    """Paginated list of login history records."""

    data: list[ModelUserLoginHistoryResponse]
    """Login history entries."""
    paging: AccountcommonPaginationV1

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelLoginHistoriesResponse":
        return cls(
            data=[
                ModelUserLoginHistoryResponse.from_dict(x) for x in d.get("Data") or []
            ],
            paging=AccountcommonPaginationV1.from_dict(d["Paging"])
            if d.get("Paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["Data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["Paging"] = self.paging.to_dict()
        return out
