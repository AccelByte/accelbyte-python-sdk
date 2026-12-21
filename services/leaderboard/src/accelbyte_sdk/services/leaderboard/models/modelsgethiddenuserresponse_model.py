# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspaginationv1_model import ModelsPaginationV1


@dataclass(kw_only=True)
class ModelsGetHiddenUserResponse:
    """Paginated list of users hidden from leaderboard rankings."""

    data: list[str]
    """List of user IDs the leaderboard hides from public rankings."""
    paging: ModelsPaginationV1

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetHiddenUserResponse":
        return cls(
            data=d.get("data", []),
            paging=ModelsPaginationV1.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
