# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .platformdlcaggresponse_model import PlatformDLCAggResponse
from .modelsimpleuserban_model import ModelSimpleUserBan
from .platformwalletaggresponse_model import PlatformWalletAggResponse


@dataclass(kw_only=True)
class ModelProgressionInfo:
    """Account progression summary including wallets and login history."""

    created_at: int
    """Unix timestamp of account creation."""
    dlcs: PlatformDLCAggResponse | None = None
    last_login_time: int | None = None
    """Unix timestamp of the most recent login."""
    namespace: str
    """Namespace the user belongs to."""
    user_ban: ModelSimpleUserBan | None = None
    wallets: list[PlatformWalletAggResponse] | None = None
    """Wallet balances associated with the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelProgressionInfo":
        return cls(
            created_at=d.get("createdAt"),
            dlcs=PlatformDLCAggResponse.from_dict(d["dlcs"]) if d.get("dlcs") else None,
            last_login_time=d.get("lastLoginTime"),
            namespace=d.get("namespace"),
            user_ban=ModelSimpleUserBan.from_dict(d["userBan"])
            if d.get("userBan")
            else None,
            wallets=[
                PlatformWalletAggResponse.from_dict(x) for x in d.get("wallets") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.dlcs is not None:
            out["dlcs"] = self.dlcs.to_dict()
        if self.last_login_time is not None:
            out["lastLoginTime"] = self.last_login_time
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_ban is not None:
            out["userBan"] = self.user_ban.to_dict()
        if self.wallets is not None:
            out["wallets"] = [x.to_dict() for x in self.wallets]
        return out
