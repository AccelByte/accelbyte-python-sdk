# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementinfo_model import EntitlementInfo


@dataclass(kw_only=True)
class EntitlementTransferResult:
    """Result of transferring entitlement uses, including updated source and target entitlement info."""

    source: EntitlementInfo | None = None
    """Updated source entitlement state after the transfer."""
    target: EntitlementInfo | None = None
    """Target entitlement state after receiving the transferred uses."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementTransferResult":
        return cls(
            source=EntitlementInfo.from_dict(d["source"]) if d.get("source") else None,
            target=EntitlementInfo.from_dict(d["target"]) if d.get("target") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.source is not None:
            out["source"] = self.source.to_dict()
        if self.target is not None:
            out["target"] = self.target.to_dict()
        return out
