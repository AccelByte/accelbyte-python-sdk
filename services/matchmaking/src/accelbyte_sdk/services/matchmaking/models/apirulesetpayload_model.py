# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIRuleSetPayload:
    """Data for creating or updating a rule set used to configure matchmaking logic."""

    data: dict[str, Any]
    """Rule set configuration data defining the matchmaking rules and criteria."""
    enable_custom_match_function: bool
    """Whether to enable a custom match function for this rule set instead of the default matchmaking logic."""
    name: str
    """Name of the rule set."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIRuleSetPayload":
        return cls(
            data=d.get("data"),
            enable_custom_match_function=d.get("enable_custom_match_function"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        if self.enable_custom_match_function is not None:
            out["enable_custom_match_function"] = self.enable_custom_match_function
        if self.name is not None:
            out["name"] = self.name
        return out
