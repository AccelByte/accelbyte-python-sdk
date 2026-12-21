# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsbulkupdateplayerrecordbykeyrequestdetail_model import (
    ModelsBulkUpdatePlayerRecordByKeyRequestDetail,
)


@dataclass(kw_only=True)
class ModelsBulkUpdatePlayerRecordsByKeyRequest:
    """Bulk player record update request keyed by record key, containing a list of user-value pairs."""

    data: list[ModelsBulkUpdatePlayerRecordByKeyRequestDetail]
    """List of player record update entries."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsBulkUpdatePlayerRecordsByKeyRequest":
        return cls(
            data=[
                ModelsBulkUpdatePlayerRecordByKeyRequestDetail.from_dict(x)
                for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
