# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgetleaderboardconfigpublicrespv1_model import (
    ModelsGetLeaderboardConfigPublicRespV1,
)
from .modelspaginationv1_model import ModelsPaginationV1


@dataclass(kw_only=True)
class ModelsGetAllLeaderboardConfigsPublicRespV1:
    """Paginated list of public leaderboard configurations."""

    data: list[ModelsGetLeaderboardConfigPublicRespV1]
    """List of public leaderboard configuration entries."""
    paging: ModelsPaginationV1

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsGetAllLeaderboardConfigsPublicRespV1":
        return cls(
            data=[
                ModelsGetLeaderboardConfigPublicRespV1.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=ModelsPaginationV1.from_dict(d["paging"])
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
