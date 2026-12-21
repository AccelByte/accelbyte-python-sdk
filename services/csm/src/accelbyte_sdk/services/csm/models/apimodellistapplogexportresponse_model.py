# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelapplogexportlistitem_model import ApimodelAppLogExportListItem
from .generatedpagination_model import GeneratedPagination


@dataclass(kw_only=True)
class ApimodelListAppLogExportResponse:
    exports: list[ApimodelAppLogExportListItem]
    paging: GeneratedPagination | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelListAppLogExportResponse":
        return cls(
            exports=[
                ApimodelAppLogExportListItem.from_dict(x)
                for x in d.get("exports") or []
            ],
            paging=GeneratedPagination.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.exports is not None:
            out["exports"] = [x.to_dict() for x in self.exports]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
