# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiModerationRuleActiveRequest:
    """Request to enable or disable a moderation rule."""

    active: bool
    """Whether the moderation rule is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiModerationRuleActiveRequest":
        return cls(
            active=d.get("active"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        return out
