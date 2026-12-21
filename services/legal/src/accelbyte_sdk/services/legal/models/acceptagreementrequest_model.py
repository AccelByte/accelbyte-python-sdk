# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AcceptAgreementRequest:
    """Policy version acceptance request submitted when accepting or revoking agreement terms."""

    is_accepted: bool
    """Whether the user accepts the policy version."""
    is_need_to_send_event_marketing: bool | None = None
    """Whether to send a marketing event on acceptance."""
    localized_policy_version_id: str
    """ID of the localized policy version the user is accepting."""
    policy_id: str
    """ID of the policy associated with the accepted version."""
    policy_version_id: str
    """ID of the policy version the user is accepting."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AcceptAgreementRequest":
        return cls(
            is_accepted=d.get("isAccepted"),
            is_need_to_send_event_marketing=d.get("isNeedToSendEventMarketing"),
            localized_policy_version_id=d.get("localizedPolicyVersionId"),
            policy_id=d.get("policyId"),
            policy_version_id=d.get("policyVersionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_accepted is not None:
            out["isAccepted"] = self.is_accepted
        if self.is_need_to_send_event_marketing is not None:
            out["isNeedToSendEventMarketing"] = self.is_need_to_send_event_marketing
        if self.localized_policy_version_id is not None:
            out["localizedPolicyVersionId"] = self.localized_policy_version_id
        if self.policy_id is not None:
            out["policyId"] = self.policy_id
        if self.policy_version_id is not None:
            out["policyVersionId"] = self.policy_version_id
        return out
