# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelstopicmemberresponse_model import ModelsTopicMemberResponse
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class ModelsTopicMemberWithPaginationResponse:
    """Paginated list of topic members."""

    data: list[ModelsTopicMemberResponse]
    """List of topic members."""
    paging: ModelsPagination
    total_data: int
    """Total number of members in the topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTopicMemberWithPaginationResponse":
        return cls(
            data=[ModelsTopicMemberResponse.from_dict(x) for x in d.get("data") or []],
            paging=ModelsPagination.from_dict(d["paging"]) if d.get("paging") else None,
            total_data=d.get("totalData"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        if self.total_data is not None:
            out["totalData"] = self.total_data
        return out
