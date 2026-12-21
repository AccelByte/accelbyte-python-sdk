# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspersonaldata_model import ModelsPersonalData
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class ModelsListPersonalDataResponse:
    """Paginated list of personal data records."""

    data: list[ModelsPersonalData]
    """Personal data records for the queried users."""
    paging: ModelsPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsListPersonalDataResponse":
        return cls(
            data=[ModelsPersonalData.from_dict(x) for x in d.get("Data") or []],
            paging=ModelsPagination.from_dict(d["Paging"]) if d.get("Paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["Data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["Paging"] = self.paging.to_dict()
        return out
