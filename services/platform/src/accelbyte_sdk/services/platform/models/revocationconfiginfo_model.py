# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementrevocationconfig_model import EntitlementRevocationConfig
from .walletrevocationconfig_model import WalletRevocationConfig


@dataclass(kw_only=True)
class RevocationConfigInfo:
    """Revocation configuration for a namespace, covering entitlement and wallet revocation behavior."""

    entitlement: EntitlementRevocationConfig | None = None
    namespace: str | None = None
    """Game namespace."""
    wallet: WalletRevocationConfig | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevocationConfigInfo":
        return cls(
            entitlement=EntitlementRevocationConfig.from_dict(d["entitlement"])
            if d.get("entitlement")
            else None,
            namespace=d.get("namespace"),
            wallet=WalletRevocationConfig.from_dict(d["wallet"])
            if d.get("wallet")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement is not None:
            out["entitlement"] = self.entitlement.to_dict()
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.wallet is not None:
            out["wallet"] = self.wallet.to_dict()
        return out
