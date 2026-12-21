# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelgoalresponse_model import ModelGoalResponse
from .modelchallengeresponse_model import ModelChallengeResponse
from .modelpagination_model import ModelPagination


@dataclass(kw_only=True)
class ModelGetGoalsResponse:
    """Paginated list of goals for a challenge."""

    data: list[ModelGoalResponse]
    """Goals on the current page."""
    meta: ModelChallengeResponse
    paging: ModelPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetGoalsResponse":
        return cls(
            data=[ModelGoalResponse.from_dict(x) for x in d.get("data") or []],
            meta=ModelChallengeResponse.from_dict(d["meta"]) if d.get("meta") else None,
            paging=ModelPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.meta is not None:
            out["meta"] = self.meta.to_dict()
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
