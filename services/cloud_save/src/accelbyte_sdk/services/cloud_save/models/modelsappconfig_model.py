# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAppConfig:
    """Configuration for an APP-type extend plugin."""

    app_name: str
    """Extend app name"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAppConfig":
        return cls(
            app_name=d.get("appName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_name is not None:
            out["appName"] = self.app_name
        return out
