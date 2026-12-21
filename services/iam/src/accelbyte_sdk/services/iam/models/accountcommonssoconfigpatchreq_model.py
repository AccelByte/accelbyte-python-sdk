# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommongroupandrolemappingforpatch_model import (
    AccountcommonGroupAndRoleMappingForPatch,
)


@dataclass(kw_only=True)
class AccountcommonSSOConfigPatchReq:
    """Partial update for SSO configuration."""

    google_key: dict[str, Any] | None = None
    """This is optional"""
    group_configs: list[AccountcommonGroupAndRoleMappingForPatch] | None = None
    """Updated group-to-role mapping configurations."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonSSOConfigPatchReq":
        return cls(
            google_key=d.get("googleKey"),
            group_configs=[
                AccountcommonGroupAndRoleMappingForPatch.from_dict(x)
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
