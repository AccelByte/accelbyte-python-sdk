# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PsnEntitlementOwnershipRequest:
    """Request to check PlayStation entitlement ownership using a PSN access token."""

    access_token: str | None = None
    """PlayStation Network access token for the user."""
    service_label: int | None = None
    """PlayStation service label to check entitlement ownership against."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PsnEntitlementOwnershipRequest":
        return cls(
            access_token=d.get("accessToken"),
            service_label=d.get("serviceLabel"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.access_token is not None:
            out["accessToken"] = self.access_token
        if self.service_label is not None:
            out["serviceLabel"] = self.service_label
        return out
