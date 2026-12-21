# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsbulkupdateplayerrecordrequestdetail_model import (
    ModelsBulkUpdatePlayerRecordRequestDetail,
)


@dataclass(kw_only=True)
class ModelsBulkUpdatePlayerRecordsRequest:
    """Bulk player record update request containing a list of key-value pairs to update."""

    data: list[ModelsBulkUpdatePlayerRecordRequestDetail]
    """List of player record update entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkUpdatePlayerRecordsRequest":
        return cls(
            data=[
                ModelsBulkUpdatePlayerRecordRequestDetail.from_dict(x)
                for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
