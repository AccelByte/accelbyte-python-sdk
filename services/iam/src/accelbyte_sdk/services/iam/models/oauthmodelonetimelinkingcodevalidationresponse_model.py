# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelOneTimeLinkingCodeValidationResponse:
    """Validation result for a one-time platform linking code."""

    expired: bool
    """Whether the one-time linking code has expired."""
    platform_id: str | None = None
    """Third-party platform identifier."""
    valid: bool
    """Whether the one-time linking code is valid."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "OauthmodelOneTimeLinkingCodeValidationResponse":
        return cls(
            expired=d.get("expired"),
            platform_id=d.get("platformId"),
            valid=d.get("valid"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.expired is not None:
            out["expired"] = self.expired
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.valid is not None:
            out["valid"] = self.valid
        return out
