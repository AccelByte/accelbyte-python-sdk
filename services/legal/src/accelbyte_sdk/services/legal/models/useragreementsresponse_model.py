# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .retrieveacceptedagreementresponse_model import RetrieveAcceptedAgreementResponse


@dataclass(kw_only=True)
class UserAgreementsResponse:
    """A DTO object for user agreements response"""

    agreements: list[RetrieveAcceptedAgreementResponse] | None = None
    """Agreement records"""
    user_id: str | None = None
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserAgreementsResponse":
        return cls(
            agreements=[
                RetrieveAcceptedAgreementResponse.from_dict(x)
                for x in d.get("agreements") or []
            ],
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.agreements is not None:
            out["agreements"] = [x.to_dict() for x in self.agreements]
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
