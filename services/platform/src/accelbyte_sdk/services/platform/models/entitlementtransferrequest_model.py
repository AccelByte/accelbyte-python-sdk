# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .publicentitlementmetadata_model import PublicEntitlementMetadata


@dataclass(kw_only=True)
class EntitlementTransferRequest:
    """Request to transfer entitlement uses to another entitlement."""

    entitlement_id: str | None = None
    """Unique identifier for the target entitlement to transfer uses to."""
    metadata: PublicEntitlementMetadata | None = None
    """Additional key-value data forwarded to AGS events. The system does not store this data in the database."""
    use_count: int | None = None
    """Number of uses to transfer. When omitted, the operation transfers all remaining uses."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementTransferRequest":
        return cls(
            entitlement_id=d.get("entitlementId"),
            metadata=PublicEntitlementMetadata.from_dict(d["metadata"])
            if d.get("metadata")
            else None,
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.metadata is not None:
            out["metadata"] = self.metadata.to_dict()
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
