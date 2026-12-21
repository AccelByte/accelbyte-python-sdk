# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OculusSubscriptionSyncRequest:
    """Request to synchronize Oculus subscription entitlements for a user."""

    skus: list[str] | None = None
    """List of Meta Quest subscription SKUs to sync. Pass an empty list or null to sync all SKUs configured in AGS subscription settings."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OculusSubscriptionSyncRequest":
        return cls(
            skus=d.get("skus", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.skus is not None:
            out["skus"] = self.skus
        return out
