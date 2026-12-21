# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementrevocationconfig_model import EntitlementRevocationConfig
from .walletrevocationconfig_model import WalletRevocationConfig


@dataclass(kw_only=True)
class RevocationConfigUpdate:
    """Request to update revocation configuration for a namespace."""

    entitlement: EntitlementRevocationConfig | None = None
    """Entitlement revocation configuration."""
    wallet: WalletRevocationConfig | None = None
    """Wallet revocation configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevocationConfigUpdate":
        return cls(
            entitlement=EntitlementRevocationConfig.from_dict(d["entitlement"])
            if d.get("entitlement")
            else None,
            wallet=WalletRevocationConfig.from_dict(d["wallet"])
            if d.get("wallet")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement is not None:
            out["entitlement"] = self.entitlement.to_dict()
        if self.wallet is not None:
            out["wallet"] = self.wallet.to_dict()
        return out
