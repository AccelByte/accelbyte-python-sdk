# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelUpdateDebugModeRequest:
    enable_debug_mode: bool

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelUpdateDebugModeRequest":
        return cls(
            enable_debug_mode=d.get("enableDebugMode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_debug_mode is not None:
            out["enableDebugMode"] = self.enable_debug_mode
        return out
