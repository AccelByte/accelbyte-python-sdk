# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodeltopicdetailresponse_model import ApimodelTopicDetailResponse
from .apimodelpaginationresponse_model import ApimodelPaginationResponse


@dataclass(kw_only=True)
class ApimodelListTopicsResponse:
    """Paginated list of async messaging topics."""

    data: list[ApimodelTopicDetailResponse]
    """List of topic detail items."""
    pagination: ApimodelPaginationResponse | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelListTopicsResponse":
        return cls(
            data=[
                ApimodelTopicDetailResponse.from_dict(x) for x in d.get("data") or []
            ],
            pagination=ApimodelPaginationResponse.from_dict(d["pagination"])
            if d.get("pagination")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.pagination is not None:
            out["pagination"] = self.pagination.to_dict()
        return out
