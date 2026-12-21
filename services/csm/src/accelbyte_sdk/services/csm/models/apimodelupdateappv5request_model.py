# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelUpdateAppV5Request:
    description: str | None = None
    enable_debug_mode: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelUpdateAppV5Request":
        return cls(
            description=d.get("description"),
            enable_debug_mode=d.get("enableDebugMode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.enable_debug_mode is not None:
            out["enableDebugMode"] = self.enable_debug_mode
        return out
