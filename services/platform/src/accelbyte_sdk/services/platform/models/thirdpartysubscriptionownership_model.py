# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ThirdPartySubscriptionOwnership:
    """Ownership record for a third-party subscription."""

    owned: bool
    """Ownership"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ThirdPartySubscriptionOwnership":
        return cls(
            owned=d.get("owned"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.owned is not None:
            out["owned"] = self.owned
        return out
