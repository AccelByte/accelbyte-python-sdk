# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserMFATokenResponse:
    """MFA challenge token issued during a login requiring multi-factor verification."""

    mfa_token: str
    """Token used to complete the MFA challenge step."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserMFATokenResponse":
        return cls(
            mfa_token=d.get("mfaToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.mfa_token is not None:
            out["mfaToken"] = self.mfa_token
        return out
