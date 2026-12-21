# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsExtendConfiguration:
    """Configuration for the Extend (custom gRPC) session integration."""

    app_name: str | None = None
    """Name of the Extend application handling session events."""
    custom_url: str | None = None
    """Custom gRPC URL for the Extend application."""
    function_flag: int | None = None
    """Bitmask indicating which session lifecycle events the service forwards to the Extend application."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsExtendConfiguration":
        return cls(
            app_name=d.get("appName"),
            custom_url=d.get("customURL"),
            function_flag=d.get("functionFlag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.custom_url is not None:
            out["customURL"] = self.custom_url
        if self.function_flag is not None:
            out["functionFlag"] = self.function_flag
        return out
