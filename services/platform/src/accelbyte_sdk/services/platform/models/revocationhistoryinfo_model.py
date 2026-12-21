# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditrevocation_model import CreditRevocation
from .entitlementrevocation_model import EntitlementRevocation
from .itemrevocation_model import ItemRevocation
from .revocationerror_model import RevocationError
from .revokeentry_model import RevokeEntry


@dataclass(kw_only=True)
class RevocationHistoryInfo:
    """Historical record of a revocation operation."""

    created_at: str | None = None
    """Timestamp when the revocation record was created. Format: ISO 8601 (RFC 3339)."""
    credit_revocations: list[CreditRevocation] | None = None
    """List of wallet credit revocations in this transaction."""
    entitlement_revocations: list[EntitlementRevocation] | None = None
    """List of entitlement revocations in this transaction."""
    id_: str | None = None
    """Unique identifier for this revocation history record."""
    item_revocations: list[ItemRevocation] | None = None
    """List of item revocations in this transaction."""
    meta: dict[str, Any] | None = None
    """Additional metadata for this revocation."""
    namespace: str | None = None
    """Game namespace."""
    revocation_errors: list[RevocationError] | None = None
    """Errors that occurred during this revocation."""
    revoke_entries: list[RevokeEntry] | None = None
    """List of revocation entries processed in this transaction."""
    source: str | None = None
    """Source that triggered this revocation."""
    status: str | None = None
    """Overall status of this revocation."""
    transaction_id: str | None = None
    """TransactionId, Order No, DLC Order No."""
    updated_at: str | None = None
    """Timestamp when the record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str | None = None
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevocationHistoryInfo":
        return cls(
            created_at=d.get("createdAt"),
            credit_revocations=[
                CreditRevocation.from_dict(x) for x in d.get("creditRevocations") or []
            ],
            entitlement_revocations=[
                EntitlementRevocation.from_dict(x)
                for x in d.get("entitlementRevocations") or []
            ],
            id_=d.get("id"),
            item_revocations=[
                ItemRevocation.from_dict(x) for x in d.get("itemRevocations") or []
            ],
            meta=d.get("meta"),
            namespace=d.get("namespace"),
            revocation_errors=[
                RevocationError.from_dict(x) for x in d.get("revocationErrors") or []
            ],
            revoke_entries=[
                RevokeEntry.from_dict(x) for x in d.get("revokeEntries") or []
            ],
            source=d.get("source"),
            status=d.get("status"),
            transaction_id=d.get("transactionId"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.credit_revocations is not None:
            out["creditRevocations"] = [x.to_dict() for x in self.credit_revocations]
        if self.entitlement_revocations is not None:
            out["entitlementRevocations"] = [
                x.to_dict() for x in self.entitlement_revocations
            ]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_revocations is not None:
            out["itemRevocations"] = [x.to_dict() for x in self.item_revocations]
        if self.meta is not None:
            out["meta"] = self.meta
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.revocation_errors is not None:
            out["revocationErrors"] = [x.to_dict() for x in self.revocation_errors]
        if self.revoke_entries is not None:
            out["revokeEntries"] = [x.to_dict() for x in self.revoke_entries]
        if self.source is not None:
            out["source"] = self.source
        if self.status is not None:
            out["status"] = self.status
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
