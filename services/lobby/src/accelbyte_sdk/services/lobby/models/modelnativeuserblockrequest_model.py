# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNativeUserBlockRequest:
    """Request to sync native platform blocked users with AccelByte."""

    platform_id: str
    """Third-party platform identifier."""
    psn_env: str | None = None
    """PlayStation Network environment. Required for PSN platforms; use prod for production or np for the test environment."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNativeUserBlockRequest":
        return cls(
            platform_id=d.get("platformId"),
            psn_env=d.get("psnEnv"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.psn_env is not None:
            out["psnEnv"] = self.psn_env
        return out
