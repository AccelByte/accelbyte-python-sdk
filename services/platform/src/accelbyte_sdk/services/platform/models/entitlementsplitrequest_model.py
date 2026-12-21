# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .publicentitlementmetadata_model import PublicEntitlementMetadata


@dataclass(kw_only=True)
class EntitlementSplitRequest:
    """Request to split a consumable entitlement's uses into a new separate entitlement."""

    metadata: PublicEntitlementMetadata | None = None
    """Additional key-value data forwarded to AGS events. The system does not store this data in the database."""
    use_count: int | None = None
    """Number of uses to split into the new entitlement."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementSplitRequest":
        return cls(
            metadata=PublicEntitlementMetadata.from_dict(d["metadata"])
            if d.get("metadata")
            else None,
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metadata is not None:
            out["metadata"] = self.metadata.to_dict()
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
