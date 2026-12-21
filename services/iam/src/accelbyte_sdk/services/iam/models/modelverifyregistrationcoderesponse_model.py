# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelVerifyRegistrationCodeResponse:
    invitation_id: str
    """ID of the pending invitation for the studio namespace in the request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelVerifyRegistrationCodeResponse":
        return cls(
            invitation_id=d.get("invitationId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.invitation_id is not None:
            out["invitationId"] = self.invitation_id
        return out
