# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .simpleentitlement_model import SimpleEntitlement
from .simpleuserdlc_model import SimpleUserDLC
from .simplewallet_model import SimpleWallet


@dataclass(kw_only=True)
class PlatformAccountClosureHistoryInfo:
    """Historical record of a platform account closure, including affected entitlements and wallets."""

    entitlements: list[SimpleEntitlement] | None = None
    """List of entitlements revoked during account closure."""
    id_: str
    """History id"""
    namespace: str
    """Game namespace."""
    platform: str
    """3rd party platform"""
    progression: str
    """History progression"""
    user_dlc_s: list[SimpleUserDLC] | None = None
    """User dlcs"""
    user_id: str
    """AccelByte user ID."""
    wallets: list[SimpleWallet] | None = None
    """List of wallets affected during account closure."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformAccountClosureHistoryInfo":
        return cls(
            entitlements=[
                SimpleEntitlement.from_dict(x) for x in d.get("entitlements") or []
            ],
            id_=d.get("id"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            progression=d.get("progression"),
            user_dlc_s=[SimpleUserDLC.from_dict(x) for x in d.get("userDlcS") or []],
            user_id=d.get("userId"),
            wallets=[SimpleWallet.from_dict(x) for x in d.get("wallets") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlements is not None:
            out["entitlements"] = [x.to_dict() for x in self.entitlements]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.progression is not None:
            out["progression"] = self.progression
        if self.user_dlc_s is not None:
            out["userDlcS"] = [x.to_dict() for x in self.user_dlc_s]
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.wallets is not None:
            out["wallets"] = [x.to_dict() for x in self.wallets]
        return out
