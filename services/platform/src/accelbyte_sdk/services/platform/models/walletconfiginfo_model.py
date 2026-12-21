# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class WalletConfigInfo:
    """Wallet configuration for a namespace, including expiration settings for paid virtual currency."""

    enable_paid_for_vc_expiration: bool | None = None
    """Whether to expire virtual currency purchased with real money."""
    namespace: str | None = None
    """Game namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "WalletConfigInfo":
        return cls(
            enable_paid_for_vc_expiration=d.get("enablePaidForVCExpiration"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_paid_for_vc_expiration is not None:
            out["enablePaidForVCExpiration"] = self.enable_paid_for_vc_expiration
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
