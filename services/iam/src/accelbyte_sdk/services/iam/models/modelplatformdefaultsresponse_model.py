# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformDefaultsResponse:
    default_scopes: list[str]
    """default OAuth scopes when no custom scopes are configured for the platform. The scopes is used for server-side token exchange or authorization url construction"""
    platform_id: str
    """platform identifier"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformDefaultsResponse":
        return cls(
            default_scopes=d.get("defaultScopes", []),
            platform_id=d.get("platformId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.default_scopes is not None:
            out["defaultScopes"] = self.default_scopes
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        return out
