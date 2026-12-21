# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelDeviceBanUpdateRequest:
    """Request to enable or disable a device ban."""

    enabled: bool
    """Whether the ban should be active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceBanUpdateRequest":
        return cls(
            enabled=d.get("enabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enabled is not None:
            out["enabled"] = self.enabled
        return out
