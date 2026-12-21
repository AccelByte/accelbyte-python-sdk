# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOExtendConfigDTO:
    """Configuration for an Extend app, including its name and namespace."""

    app_name: str
    """Extend app name"""
    namespace: str
    """Extend app namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOExtendConfigDTO":
        return cls(
            app_name=d.get("appName"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
