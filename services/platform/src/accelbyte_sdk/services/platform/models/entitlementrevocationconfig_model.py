# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .consumableentitlementrevocationconfig_model import (
    ConsumableEntitlementRevocationConfig,
)
from .durableentitlementrevocationconfig_model import DurableEntitlementRevocationConfig


@dataclass(kw_only=True)
class EntitlementRevocationConfig:
    """Revocation configuration for consumable and durable entitlements."""

    consumable: ConsumableEntitlementRevocationConfig | None = None
    """Revocation configuration for consumable entitlements."""
    durable: DurableEntitlementRevocationConfig | None = None
    """Revocation configuration for durable entitlements."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementRevocationConfig":
        return cls(
            consumable=ConsumableEntitlementRevocationConfig.from_dict(d["consumable"])
            if d.get("consumable")
            else None,
            durable=DurableEntitlementRevocationConfig.from_dict(d["durable"])
            if d.get("durable")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.consumable is not None:
            out["consumable"] = self.consumable.to_dict()
        if self.durable is not None:
            out["durable"] = self.durable.to_dict()
        return out
