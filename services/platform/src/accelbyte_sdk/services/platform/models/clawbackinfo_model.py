# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClawbackInfo:
    """IAP clawback event record from a third-party platform, including feedback and processing status."""

    created_at: str | None = None
    """Created at time"""
    dry_run: bool | None = None
    """Whether this is a dry-run test event that does not trigger actual processing."""
    event_content: dict[str, Any] | None = None
    """Source event content"""
    event_id: str | None = None
    """Third-party Event id / notification id"""
    event_type: str | None = None
    """Type of clawback event from the third-party payment platform."""
    external_order_id: str | None = None
    """Third-party order id"""
    feedback_content: dict[str, Any] | None = None
    """Feedback Content to third-party platform"""
    feedback_status: str | None = None
    """Status of the feedback sent to the third-party platform. Valid values: FAIL, INIT, SUCCESS."""
    feedback_status_reason: str | None = None
    """Reason for the feedback status returned to the third-party platform."""
    id_: str
    """Unique identifier for this clawback record."""
    namespace: str
    """Game namespace"""
    platform: str | None = None
    """Third party platform name, currently only support PLAYSTATION"""
    process_id: str | None = None
    """ProcessId is fulfillment history id if event type is CHARGEBACK REVERSAL, and processId is revocation history id if event type is CHARGEBACK/REFUND"""
    status: str | None = None
    """Process status"""
    status_reason: str | None = None
    """Process status reason"""
    updated_at: str | None = None
    """Updated at time"""
    user_id: str | None = None
    """AGS user id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClawbackInfo":
        return cls(
            created_at=d.get("createdAt"),
            dry_run=d.get("dryRun"),
            event_content=d.get("eventContent"),
            event_id=d.get("eventId"),
            event_type=d.get("eventType"),
            external_order_id=d.get("externalOrderId"),
            feedback_content=d.get("feedbackContent"),
            feedback_status=d.get("feedbackStatus"),
            feedback_status_reason=d.get("feedbackStatusReason"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            process_id=d.get("processId"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.dry_run is not None:
            out["dryRun"] = self.dry_run
        if self.event_content is not None:
            out["eventContent"] = self.event_content
        if self.event_id is not None:
            out["eventId"] = self.event_id
        if self.event_type is not None:
            out["eventType"] = self.event_type
        if self.external_order_id is not None:
            out["externalOrderId"] = self.external_order_id
        if self.feedback_content is not None:
            out["feedbackContent"] = self.feedback_content
        if self.feedback_status is not None:
            out["feedbackStatus"] = self.feedback_status
        if self.feedback_status_reason is not None:
            out["feedbackStatusReason"] = self.feedback_status_reason
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.process_id is not None:
            out["processId"] = self.process_id
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
