# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelStartAppLogExportResponse:
    export_id: str
    status: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelStartAppLogExportResponse":
        return cls(
            export_id=d.get("exportId"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.export_id is not None:
            out["exportId"] = self.export_id
        if self.status is not None:
            out["status"] = self.status
        return out
