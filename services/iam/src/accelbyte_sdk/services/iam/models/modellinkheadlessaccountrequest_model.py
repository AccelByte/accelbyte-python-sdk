# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelLinkHeadlessAccountRequest:
    """Request to link a headless account using a one-time link code."""

    chosen_namespaces: list[str]
    """Namespaces selected to merge from the headless account."""
    one_time_link_code: str
    """One-time code to confirm the headless account link."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelLinkHeadlessAccountRequest":
        return cls(
            chosen_namespaces=d.get("chosenNamespaces", []),
            one_time_link_code=d.get("oneTimeLinkCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.chosen_namespaces is not None:
            out["chosenNamespaces"] = self.chosen_namespaces
        if self.one_time_link_code is not None:
            out["oneTimeLinkCode"] = self.one_time_link_code
        return out
