# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCategoryHook:
    """Webhook hook configuration for an inbox category."""

    driver: str | None = None
    """Webhook driver type."""
    params: dict[str, Any] | None = None
    """Parameters for the webhook driver."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCategoryHook":
        return cls(
            driver=d.get("driver"),
            params=d.get("params"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.driver is not None:
            out["driver"] = self.driver
        if self.params is not None:
            out["params"] = self.params
        return out
