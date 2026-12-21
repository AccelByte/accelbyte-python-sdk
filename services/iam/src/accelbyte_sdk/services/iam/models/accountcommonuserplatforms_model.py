# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonuserplatforminfo_model import AccountcommonUserPlatformInfo


@dataclass(kw_only=True)
class AccountcommonUserPlatforms:
    """Map of user IDs to their linked platform accounts."""

    user_id_platforms: list[AccountcommonUserPlatformInfo]
    """Mapping of user IDs to platform account lists."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonUserPlatforms":
        return cls(
            user_id_platforms=[
                AccountcommonUserPlatformInfo.from_dict(x)
                for x in d.get("userIdPlatforms") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id_platforms is not None:
            out["userIdPlatforms"] = [x.to_dict() for x in self.user_id_platforms]
        return out
