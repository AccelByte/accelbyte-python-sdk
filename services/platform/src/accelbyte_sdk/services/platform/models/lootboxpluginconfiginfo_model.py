# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .appconfig_model import AppConfig
from .publiccustomconfiginfo_model import PublicCustomConfigInfo


@dataclass(kw_only=True)
class LootBoxPluginConfigInfo:
    """Plugin configuration for custom loot box roll behavior, specifying the extension type and backend."""

    app_config: AppConfig | None = None
    """App extension backend configuration for loot box rolls."""
    custom_config: PublicCustomConfigInfo | None = None
    """Custom gRPC backend configuration for loot box rolls."""
    extend_type: str | None = None
    """Extension backend type for loot box rolls. Valid values: APP, CUSTOM."""
    namespace: str
    """Game namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LootBoxPluginConfigInfo":
        return cls(
            app_config=AppConfig.from_dict(d["appConfig"])
            if d.get("appConfig")
            else None,
            custom_config=PublicCustomConfigInfo.from_dict(d["customConfig"])
            if d.get("customConfig")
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
        if self.extend_type is not None:
            out["extendType"] = self.extend_type
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
