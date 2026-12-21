# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LegalAcceptedPoliciesRequest:
    """Policy acceptance entries for a user consent submission."""

    is_accepted: bool
    """Whether the user accepted the policy version."""
    localized_policy_version_id: str
    """Unique identifier for the localized policy version."""
    policy_id: str
    """Unique identifier for the policy."""
    policy_version_id: str
    """Unique identifier for the policy version."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LegalAcceptedPoliciesRequest":
        return cls(
            is_accepted=d.get("isAccepted"),
            localized_policy_version_id=d.get("localizedPolicyVersionId"),
            policy_id=d.get("policyId"),
            policy_version_id=d.get("policyVersionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_accepted is not None:
            out["isAccepted"] = self.is_accepted
        if self.localized_policy_version_id is not None:
            out["localizedPolicyVersionId"] = self.localized_policy_version_id
        if self.policy_id is not None:
            out["policyId"] = self.policy_id
        if self.policy_version_id is not None:
            out["policyVersionId"] = self.policy_version_id
        return out
