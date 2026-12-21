# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserpersonaldata_model import ModelsUserPersonalData
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class ModelsUserPersonalDataResponse:
    """Paginated list of personal data request records for the current user."""

    data: list[ModelsUserPersonalData]
    """Personal data request records for the current user."""
    paging: ModelsPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserPersonalDataResponse":
        return cls(
            data=[ModelsUserPersonalData.from_dict(x) for x in d.get("Data") or []],
            paging=ModelsPagination.from_dict(d["Paging"]) if d.get("Paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["Data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["Paging"] = self.paging.to_dict()
        return out
