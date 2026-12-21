# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelpluginasignmentappconfig_model import ModelPluginAsignmentAppConfig
from .modelpluginassignmentcustomconfig_model import ModelPluginAssignmentCustomConfig


@dataclass(kw_only=True)
class ModelPluginAssignmentResponse:
    """Assignment plugin configuration for a namespace."""

    app_config: ModelPluginAsignmentAppConfig | None = None
    custom_config: ModelPluginAssignmentCustomConfig | None = None
    extend_type: str
    """Plugin hosting type. Valid values: APP (AccelByte-hosted), CUSTOM (gRPC server)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPluginAssignmentResponse":
        return cls(
            app_config=ModelPluginAsignmentAppConfig.from_dict(d["appConfig"])
            if d.get("appConfig")
            else None,
            custom_config=ModelPluginAssignmentCustomConfig.from_dict(d["customConfig"])
            if d.get("customConfig")
            else None,
            extend_type=d.get("extendType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_config is not None:
            out["appConfig"] = self.app_config.to_dict()
        if self.custom_config is not None:
            out["customConfig"] = self.custom_config.to_dict()
        if self.extend_type is not None:
            out["extendType"] = self.extend_type
        return out
