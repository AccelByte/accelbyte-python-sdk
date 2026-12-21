# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementConfigInfo:
    """Entitlement configuration settings for a namespace."""

    enable_entitlement_origin_feature: bool | None = None
    """Whether entitlement origin tracking is active for this namespace. Defaults to false when not specified."""
    namespace: str | None = None
    """Game namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementConfigInfo":
        return cls(
            enable_entitlement_origin_feature=d.get("enableEntitlementOriginFeature"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_entitlement_origin_feature is not None:
            out[
                "enableEntitlementOriginFeature"
            ] = self.enable_entitlement_origin_feature
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
