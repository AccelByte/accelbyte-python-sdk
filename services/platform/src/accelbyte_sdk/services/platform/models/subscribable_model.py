# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Subscribable:
    """Subscription eligibility status for an item."""

    subscribable: bool
    """Whether the item is available for subscription."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Subscribable":
        return cls(
            subscribable=d.get("subscribable"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.subscribable is not None:
            out["subscribable"] = self.subscribable
        return out
