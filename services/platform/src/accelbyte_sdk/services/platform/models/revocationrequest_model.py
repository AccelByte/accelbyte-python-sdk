# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .revokeentry_model import RevokeEntry


@dataclass(kw_only=True)
class RevocationRequest:
    """Request to revoke entitlements, items, or wallet credits from a user."""

    meta: dict[str, Any] | None = None
    """Source meta info, like DLC transaction id, order no."""
    reason: str | None = None
    """Reason for revoking the entries."""
    request_id: str | None = None
    """Unique request ID for idempotency; the service rejects duplicate IDs received within 24 hours."""
    revoke_entries: list[RevokeEntry] | None = None
    """List of entries to revoke."""
    source: str | None = None
    """Revoke source"""
    transaction_id: str | None = None
    """Transaction id: DLC Order No, Order No. This is for external reference id , use request_id for idempotent request"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevocationRequest":
        return cls(
            meta=d.get("meta"),
            reason=d.get("reason"),
            request_id=d.get("requestId"),
            revoke_entries=[
                RevokeEntry.from_dict(x) for x in d.get("revokeEntries") or []
            ],
            source=d.get("source"),
            transaction_id=d.get("transactionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.meta is not None:
            out["meta"] = self.meta
        if self.reason is not None:
            out["reason"] = self.reason
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.revoke_entries is not None:
            out["revokeEntries"] = [x.to_dict() for x in self.revoke_entries]
        if self.source is not None:
            out["source"] = self.source
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        return out
