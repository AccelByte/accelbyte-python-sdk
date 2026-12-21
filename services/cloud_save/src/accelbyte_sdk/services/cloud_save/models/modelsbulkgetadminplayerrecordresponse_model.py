# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsadminplayerrecordresponse_model import ModelsAdminPlayerRecordResponse


@dataclass(kw_only=True)
class ModelsBulkGetAdminPlayerRecordResponse:
    """Bulk response containing admin player records."""

    data: list[ModelsAdminPlayerRecordResponse]
    """List of admin player records."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkGetAdminPlayerRecordResponse":
        return cls(
            data=[
                ModelsAdminPlayerRecordResponse.from_dict(x)
                for x in d.get("data") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
