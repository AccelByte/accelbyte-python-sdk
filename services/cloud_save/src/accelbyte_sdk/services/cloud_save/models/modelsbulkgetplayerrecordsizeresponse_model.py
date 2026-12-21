# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsplayerrecordsizeresponse_model import ModelsPlayerRecordSizeResponse


@dataclass(kw_only=True)
class ModelsBulkGetPlayerRecordSizeResponse:
    """Bulk response containing player record sizes."""

    data: list[ModelsPlayerRecordSizeResponse]
    """List of player record size entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkGetPlayerRecordSizeResponse":
        return cls(
            data=[
                ModelsPlayerRecordSizeResponse.from_dict(x) for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
