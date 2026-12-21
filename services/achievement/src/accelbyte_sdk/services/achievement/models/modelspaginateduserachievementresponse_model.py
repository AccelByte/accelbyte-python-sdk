# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsadditionalinfo_model import ModelsAdditionalInfo
from .modelsuserachievementresponse_model import ModelsUserAchievementResponse
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class ModelsPaginatedUserAchievementResponse:
    """Paginated list of user achievement records."""

    count_info: ModelsAdditionalInfo
    data: list[ModelsUserAchievementResponse]
    """User achievement records returned for the current page."""
    paging: ModelsPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPaginatedUserAchievementResponse":
        return cls(
            count_info=ModelsAdditionalInfo.from_dict(d["countInfo"])
            if d.get("countInfo")
            else None,
            data=[
                ModelsUserAchievementResponse.from_dict(x) for x in d.get("data") or []
            ],
            paging=ModelsPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count_info is not None:
            out["countInfo"] = self.count_info.to_dict()
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
