# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelnotificationtopicresponsev1_model import ModelNotificationTopicResponseV1
from .modelpagination_model import ModelPagination


@dataclass(kw_only=True)
class ModelGetAllNotificationTopicsResponse:
    """Paginated list of notification topics in a namespace."""

    data: list[ModelNotificationTopicResponseV1]
    """List of notification topic records."""
    paging: ModelPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetAllNotificationTopicsResponse":
        return cls(
            data=[
                ModelNotificationTopicResponseV1.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=ModelPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
