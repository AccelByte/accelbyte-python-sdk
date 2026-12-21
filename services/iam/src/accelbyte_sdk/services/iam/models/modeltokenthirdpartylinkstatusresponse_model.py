# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelTokenThirdPartyLinkStatusResponse:
    """Status of a third-party platform account link for a token."""

    linked: bool
    """Whether the third-party account is currently linked."""
    platform_token: str | None = None
    """Access token from the third-party platform."""
    sandbox_id: str | None = None
    """Sandbox environment identifier for the platform integration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTokenThirdPartyLinkStatusResponse":
        return cls(
            linked=d.get("linked"),
            platform_token=d.get("platformToken"),
            sandbox_id=d.get("sandboxId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.linked is not None:
            out["linked"] = self.linked
        if self.platform_token is not None:
            out["platformToken"] = self.platform_token
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        return out
