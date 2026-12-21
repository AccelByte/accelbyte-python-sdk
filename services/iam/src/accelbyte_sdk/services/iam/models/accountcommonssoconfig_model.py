# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommongroupandrolemappingforupdate_model import (
    AccountcommonGroupAndRoleMappingForUpdate,
)


@dataclass(kw_only=True)
class AccountcommonSSOConfig:
    """SSO configuration with Google key and group-to-role mappings."""

    google_key: dict[str, Any]
    """Can't be null, If empty, need set it as {}'"""
    group_configs: list[AccountcommonGroupAndRoleMappingForUpdate]
    """Group-to-role mapping configurations for SSO login."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonSSOConfig":
        return cls(
            google_key=d.get("googleKey"),
            group_configs=[
                AccountcommonGroupAndRoleMappingForUpdate.from_dict(x)
                for x in d.get("groupConfigs") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.google_key is not None:
            out["googleKey"] = self.google_key
        if self.group_configs is not None:
            out["groupConfigs"] = [x.to_dict() for x in self.group_configs]
        return out
