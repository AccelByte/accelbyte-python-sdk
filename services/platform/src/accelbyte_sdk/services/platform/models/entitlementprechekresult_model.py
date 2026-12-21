# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementPrechekResult:
    """Result of an entitlement revocation pre-check."""

    is_revoke_possible: bool | None = None
    """Whether the system can revoke the entitlement. Defaults to false when not specified."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementPrechekResult":
        return cls(
            is_revoke_possible=d.get("isRevokePossible"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_revoke_possible is not None:
            out["isRevokePossible"] = self.is_revoke_possible
        return out
