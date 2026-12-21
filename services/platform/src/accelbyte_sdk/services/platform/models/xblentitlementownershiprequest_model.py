# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblEntitlementOwnershipRequest:
    """Request to check Xbox entitlement ownership for a user."""

    delegation_token: str | None = None
    """Delegation token used to check Xbox entitlement ownership."""
    sandbox_id: str | None = None
    """Sandbox identifier for the Xbox environment."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblEntitlementOwnershipRequest":
        return cls(
            delegation_token=d.get("delegationToken"),
            sandbox_id=d.get("sandboxId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.delegation_token is not None:
            out["delegationToken"] = self.delegation_token
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        return out
