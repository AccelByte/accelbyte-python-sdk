# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .legalacceptedpoliciesrequest_model import LegalAcceptedPoliciesRequest
from .accountuserinfo_model import AccountUserInfo


@dataclass(kw_only=True)
class AccountCreateTestUsersRequest:
    """Request body for bulk creating test user accounts."""

    accepted_policies: list[LegalAcceptedPoliciesRequest] | None = None
    """List of policies the users have agreed to."""
    count: int
    """Number of test users to create."""
    user_info: AccountUserInfo

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountCreateTestUsersRequest":
        return cls(
            accepted_policies=[
                LegalAcceptedPoliciesRequest.from_dict(x)
                for x in d.get("acceptedPolicies") or []
            ],
            count=d.get("count"),
            user_info=AccountUserInfo.from_dict(d["userInfo"])
            if d.get("userInfo")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accepted_policies is not None:
            out["acceptedPolicies"] = [x.to_dict() for x in self.accepted_policies]
        if self.count is not None:
            out["count"] = self.count
        if self.user_info is not None:
            out["userInfo"] = self.user_info.to_dict()
        return out
