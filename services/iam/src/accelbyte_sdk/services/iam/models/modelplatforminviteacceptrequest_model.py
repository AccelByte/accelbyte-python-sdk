# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .legalacceptedpoliciesrequest_model import LegalAcceptedPoliciesRequest


@dataclass(kw_only=True)
class ModelPlatformInviteAcceptRequest:
    accepted_policies: list[LegalAcceptedPoliciesRequest] | None = None
    """List of policies the user has agreed to."""
    country: str
    """Country code. Format: ISO 3166-1 alpha-2."""
    linking_token: str
    """Linking token returned when the platform account is not linked to any account."""
    reach_minimum_age: bool
    """Whether the user has confirmed they meet the age requirement."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformInviteAcceptRequest":
        return cls(
            accepted_policies=[
                LegalAcceptedPoliciesRequest.from_dict(x)
                for x in d.get("acceptedPolicies") or []
            ],
            country=d.get("country"),
            linking_token=d.get("linkingToken"),
            reach_minimum_age=d.get("reachMinimumAge"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted_policies is not None:
            out["acceptedPolicies"] = [x.to_dict() for x in self.accepted_policies]
        if self.country is not None:
            out["country"] = self.country
        if self.linking_token is not None:
            out["linkingToken"] = self.linking_token
        if self.reach_minimum_age is not None:
            out["reachMinimumAge"] = self.reach_minimum_age
        return out
