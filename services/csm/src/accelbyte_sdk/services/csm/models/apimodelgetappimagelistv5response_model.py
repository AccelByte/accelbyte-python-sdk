# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelgetappimagelistv5dataitem_model import ApimodelGetAppImageListV5DataItem
from .generatedpagination_model import GeneratedPagination


@dataclass(kw_only=True)
class ApimodelGetAppImageListV5Response:
    data: list[ApimodelGetAppImageListV5DataItem]
    paging: GeneratedPagination | None = None
    vulnerability_status: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelGetAppImageListV5Response":
        return cls(
            data=[
                ApimodelGetAppImageListV5DataItem.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=GeneratedPagination.from_dict(d["paging"])
            if d.get("paging")
            else None,
            vulnerability_status=d.get("vulnerabilityStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        if self.vulnerability_status is not None:
            out["vulnerabilityStatus"] = self.vulnerability_status
        return out
