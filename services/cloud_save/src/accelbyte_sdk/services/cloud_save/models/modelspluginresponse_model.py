# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsappconfig_model import ModelsAppConfig
from .modelscustomconfig_model import ModelsCustomConfig
from .modelscustomfunction_model import ModelsCustomFunction


@dataclass(kw_only=True)
class ModelsPluginResponse:
    """Current configuration of the CloudSave extend plugin."""

    app_config: ModelsAppConfig | None = None
    """Config for APP extend type"""
    custom_config: ModelsCustomConfig | None = None
    """Config for CUSTOM extend type"""
    custom_function: ModelsCustomFunction
    """Custom validation hooks available for extension."""
    extend_type: str
    """Plugin extend type"""
    namespace: str
    """Namespace of the game"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPluginResponse":
        return cls(
            app_config=ModelsAppConfig.from_dict(d["appConfig"])
            if d.get("appConfig")
            else None,
            custom_config=ModelsCustomConfig.from_dict(d["customConfig"])
            if d.get("customConfig")
            else None,
            custom_function=ModelsCustomFunction.from_dict(d["customFunction"])
            if d.get("customFunction")
            else None,
            extend_type=d.get("extendType"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_config is not None:
            out["appConfig"] = self.app_config.to_dict()
        if self.custom_config is not None:
            out["customConfig"] = self.custom_config.to_dict()
        if self.custom_function is not None:
            out["customFunction"] = self.custom_function.to_dict()
        if self.extend_type is not None:
            out["extendType"] = self.extend_type
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
