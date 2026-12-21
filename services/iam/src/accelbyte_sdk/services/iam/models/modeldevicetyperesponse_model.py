# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelDeviceTypeResponse:
    """Device type entry, including the type name and ban count."""

    device_type: str
    """Device type category."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceTypeResponse":
        return cls(
            device_type=d.get("deviceType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.device_type is not None:
            out["deviceType"] = self.device_type
        return out
