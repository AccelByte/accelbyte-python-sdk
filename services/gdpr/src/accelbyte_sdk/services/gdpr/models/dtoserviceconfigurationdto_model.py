# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .dtoextendconfigdto_model import DTOExtendConfigDTO
from .dtoserviceconfigdto_model import DTOServiceConfigDTO


@dataclass(kw_only=True)
class DTOServiceConfigurationDTO:
    """Configuration for a registered service handling GDPR data retrieval or deletion operations."""

    extend_config: DTOExtendConfigDTO | None = None
    """Extend configuration detail, required when 'type' is 'EXTEND'"""
    id_: str
    """Service id"""
    package: str | None = None
    """Associated AccelByte package (e.g., foundations, online, multiplayer)"""
    service_config: DTOServiceConfigDTO | None = None
    """Service configuration detail, required when 'type' is 'SERVICE'"""
    type_: str
    """Service type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOServiceConfigurationDTO":
        return cls(
            extend_config=DTOExtendConfigDTO.from_dict(d["extendConfig"])
            if d.get("extendConfig")
            else None,
            id_=d.get("id"),
            package=d.get("package"),
            service_config=DTOServiceConfigDTO.from_dict(d["serviceConfig"])
            if d.get("serviceConfig")
            else None,
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.extend_config is not None:
            out["extendConfig"] = self.extend_config.to_dict()
        if self.id_ is not None:
            out["id"] = self.id_
        if self.package is not None:
            out["package"] = self.package
        if self.service_config is not None:
            out["serviceConfig"] = self.service_config.to_dict()
        if self.type_ is not None:
            out["type"] = self.type_
        return out
