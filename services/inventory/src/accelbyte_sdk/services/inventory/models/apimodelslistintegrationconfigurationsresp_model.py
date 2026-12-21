# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsintegrationconfigurationresp_model import (
    ApimodelsIntegrationConfigurationResp,
)
from .apimodelspaging_model import ApimodelsPaging


@dataclass(kw_only=True)
class ApimodelsListIntegrationConfigurationsResp:
    """Paginated response containing integration configurations."""

    data: list[ApimodelsIntegrationConfigurationResp]
    """List of integration configurations in the current result page."""
    paging: ApimodelsPaging

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsListIntegrationConfigurationsResp":
        return cls(
            data=[
                ApimodelsIntegrationConfigurationResp.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=ApimodelsPaging.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
