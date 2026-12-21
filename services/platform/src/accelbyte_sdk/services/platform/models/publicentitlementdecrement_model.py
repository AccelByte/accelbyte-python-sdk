# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .publicentitlementmetadata_model import PublicEntitlementMetadata


@dataclass(kw_only=True)
class PublicEntitlementDecrement:
    """A DTO object for entitlement decrement."""

    metadata: PublicEntitlementMetadata | None = None
    """Additional metadata forwarded with the decrement event. The system does not persist this data."""
    options: list[str] | None = None
    """Options available when the entitlement class is OPTIONBOX."""
    request_id: str | None = None
    """Optional client-provided request ID for idempotency; the system rejects duplicate IDs within 24 hours."""
    use_count: int | None = None
    """The count to decrease, 1 for default, option box entitlement only allow 1"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PublicEntitlementDecrement":
        return cls(
            metadata=PublicEntitlementMetadata.from_dict(d["metadata"])
            if d.get("metadata")
            else None,
            options=d.get("options", []),
            request_id=d.get("requestId"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metadata is not None:
            out["metadata"] = self.metadata.to_dict()
        if self.options is not None:
            out["options"] = self.options
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
