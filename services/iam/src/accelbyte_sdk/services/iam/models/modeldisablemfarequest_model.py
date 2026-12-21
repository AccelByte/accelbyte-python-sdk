# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelDisableMFARequest:
    """Request to disable a two-factor authentication factor."""

    factor: str | None = None
    """MFA factor type to disable."""
    mfa_token: str | None = None
    """Current MFA token to confirm the disable operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDisableMFARequest":
        return cls(
            factor=d.get("factor"),
            mfa_token=d.get("mfaToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.factor is not None:
            out["factor"] = self.factor
        if self.mfa_token is not None:
            out["mfaToken"] = self.mfa_token
        return out
