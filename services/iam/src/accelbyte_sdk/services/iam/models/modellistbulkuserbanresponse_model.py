# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelfailedbanunbanuser_model import ModelFailedBanUnbanUser
from .modeluserbanresponse_model import ModelUserBanResponse


@dataclass(kw_only=True)
class ModelListBulkUserBanResponse:
    """Results of a bulk ban operation."""

    failed_bans: list[ModelFailedBanUnbanUser]
    """List of ban operations that failed."""
    success_bans: list[ModelUserBanResponse]
    """List of ban records successfully created."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelListBulkUserBanResponse":
        return cls(
            failed_bans=[
                ModelFailedBanUnbanUser.from_dict(x) for x in d.get("failedBans") or []
            ],
            success_bans=[
                ModelUserBanResponse.from_dict(x) for x in d.get("successBans") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed_bans is not None:
            out["failedBans"] = [x.to_dict() for x in self.failed_bans]
        if self.success_bans is not None:
            out["successBans"] = [x.to_dict() for x in self.success_bans]
        return out
