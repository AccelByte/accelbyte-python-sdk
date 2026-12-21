# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeldeviceuserresponse_model import ModelDeviceUserResponse


@dataclass(kw_only=True)
class ModelDeviceUsersResponse:
    """List of user sessions for a device."""

    users: list[ModelDeviceUserResponse]
    """List of user session entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceUsersResponse":
        return cls(
            users=[ModelDeviceUserResponse.from_dict(x) for x in d.get("users") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.users is not None:
            out["users"] = [x.to_dict() for x in self.users]
        return out
