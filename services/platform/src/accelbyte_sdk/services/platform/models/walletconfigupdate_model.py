# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class WalletConfigUpdate:
    """Request to update wallet configuration settings."""

    enable_paid_for_vc_expiration: bool
    """Whether to expire virtual currency purchased with real money."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "WalletConfigUpdate":
        return cls(
            enable_paid_for_vc_expiration=d.get("enablePaidForVCExpiration"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_paid_for_vc_expiration is not None:
            out["enablePaidForVCExpiration"] = self.enable_paid_for_vc_expiration
        return out
