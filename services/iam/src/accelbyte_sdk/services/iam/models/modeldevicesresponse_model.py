# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeldeviceresponse_model import ModelDeviceResponse


@dataclass(kw_only=True)
class ModelDevicesResponse:
    """List of devices associated with a user."""

    devices: list[ModelDeviceResponse]
    """List of device entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDevicesResponse":
        return cls(
            devices=[ModelDeviceResponse.from_dict(x) for x in d.get("devices") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.devices is not None:
            out["devices"] = [x.to_dict() for x in self.devices]
        return out
