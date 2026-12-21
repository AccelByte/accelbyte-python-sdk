# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ConditionMatchResult:
    """Result of evaluating purchase conditions, indicating whether conditions matched and why."""

    matched: bool | None = None
    """Whether all conditions in the group matched."""
    matched_conditions: list[dict[str, Any]] | None = None
    """Conditions the user satisfied."""
    not_match_reason: str | None = None
    """Reason why one or more conditions were not met."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ConditionMatchResult":
        return cls(
            matched=d.get("matched"),
            matched_conditions=d.get("matchedConditions", []),
            not_match_reason=d.get("notMatchReason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.matched is not None:
            out["matched"] = self.matched
        if self.matched_conditions is not None:
            out["matchedConditions"] = self.matched_conditions
        if self.not_match_reason is not None:
            out["notMatchReason"] = self.not_match_reason
        return out
