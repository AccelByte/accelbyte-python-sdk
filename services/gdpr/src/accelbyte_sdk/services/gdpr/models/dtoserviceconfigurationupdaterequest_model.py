# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .dtoserviceconfigurationdto_model import DTOServiceConfigurationDTO


@dataclass(kw_only=True)
class DTOServiceConfigurationUpdateRequest:
    """Request body for updating registered service configurations."""

    services: list[DTOServiceConfigurationDTO]
    """List of service configurations to register or update."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOServiceConfigurationUpdateRequest":
        return cls(
            services=[
                DTOServiceConfigurationDTO.from_dict(x) for x in d.get("services") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.services is not None:
            out["services"] = [x.to_dict() for x in self.services]
        return out
