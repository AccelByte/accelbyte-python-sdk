# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementoriginsyncresult_model import EntitlementOriginSyncResult
from .entitlementsummary_model import EntitlementSummary
from .revocationresult_model import RevocationResult
from .revokeresult_model import RevokeResult
from .platformreward_model import PlatformReward


@dataclass(kw_only=True)
class DLCRecord:
    """Record of DLC entitlement sync and reward fulfillment status for a user."""

    dlc_reward_version: int | None = None
    """Version number of the DLC reward configuration applied."""
    entitlement_origin_sync_result: list[EntitlementOriginSyncResult] | None = None
    """Per-platform entitlement origin sync results."""
    entitlement_origin_sync_status: str | None = None
    """Overall sync status of DLC entitlement origins. Valid values: NOT_SYNCED, SYNCED, SYNCED_FAILED."""
    entitlement_summaries: list[EntitlementSummary] | None = None
    """Summaries of entitlements granted from the DLC."""
    id_: str | None = None
    """Unique identifier for the DLC record."""
    metadata: dict[str, Any] | None = None
    """Additional metadata associated with the DLC record."""
    obtained_at: str | None = None
    """Timestamp when the user obtained the DLC. Format: ISO 8601 (RFC 3339)."""
    revocation_result: RevocationResult | None = None
    revoke_results: list[RevokeResult] | None = None
    """Results of individual entitlement revocation attempts."""
    revoked_at: str | None = None
    """Timestamp when the system revoked the DLC. Format: ISO 8601 (RFC 3339)."""
    rewards: list[PlatformReward] | None = None
    """Platform rewards granted by the DLC."""
    sources: list[str] | None = None
    """DLC source identifiers associated with this record."""
    status: str | None = None
    """Fulfillment status of the DLC record. Valid values: FULFILLED, REVOKED, REVOKE_FAILED."""
    transaction_id: str | None = None
    """Unique identifier for the transaction associated with this DLC record."""
    version: int | None = None
    """Version number of the DLC record."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DLCRecord":
        return cls(
            dlc_reward_version=d.get("dlcRewardVersion"),
            entitlement_origin_sync_result=[
                EntitlementOriginSyncResult.from_dict(x)
                for x in d.get("entitlementOriginSyncResult") or []
            ],
            entitlement_origin_sync_status=d.get("entitlementOriginSyncStatus"),
            entitlement_summaries=[
                EntitlementSummary.from_dict(x)
                for x in d.get("entitlementSummaries") or []
            ],
            id_=d.get("id"),
            metadata=d.get("metadata"),
            obtained_at=d.get("obtainedAt"),
            revocation_result=RevocationResult.from_dict(d["revocationResult"])
            if d.get("revocationResult")
            else None,
            revoke_results=[
                RevokeResult.from_dict(x) for x in d.get("revokeResults") or []
            ],
            revoked_at=d.get("revokedAt"),
            rewards=[PlatformReward.from_dict(x) for x in d.get("rewards") or []],
            sources=d.get("sources", []),
            status=d.get("status"),
            transaction_id=d.get("transactionId"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.dlc_reward_version is not None:
            out["dlcRewardVersion"] = self.dlc_reward_version
        if self.entitlement_origin_sync_result is not None:
            out["entitlementOriginSyncResult"] = [
                x.to_dict() for x in self.entitlement_origin_sync_result
            ]
        if self.entitlement_origin_sync_status is not None:
            out["entitlementOriginSyncStatus"] = self.entitlement_origin_sync_status
        if self.entitlement_summaries is not None:
            out["entitlementSummaries"] = [
                x.to_dict() for x in self.entitlement_summaries
            ]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.obtained_at is not None:
            out["obtainedAt"] = self.obtained_at
        if self.revocation_result is not None:
            out["revocationResult"] = self.revocation_result.to_dict()
        if self.revoke_results is not None:
            out["revokeResults"] = [x.to_dict() for x in self.revoke_results]
        if self.revoked_at is not None:
            out["revokedAt"] = self.revoked_at
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        if self.sources is not None:
            out["sources"] = self.sources
        if self.status is not None:
            out["status"] = self.status
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.version is not None:
            out["version"] = self.version
        return out
