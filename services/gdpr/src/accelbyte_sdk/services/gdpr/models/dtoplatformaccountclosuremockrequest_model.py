# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOPlatformAccountClosureMockRequest:
    """Mock closure request for testing the platform account closure flow."""

    platform_user_id: str
    """Platform user ID to simulate account closure for."""
    sandbox: str
    """Sandbox environment identifier for the platform."""
    start_immediately: bool
    """Start the account closure process immediately"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOPlatformAccountClosureMockRequest":
        return cls(
            platform_user_id=d.get("platformUserId"),
            sandbox=d.get("sandbox"),
            start_immediately=d.get("startImmediately"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.sandbox is not None:
            out["sandbox"] = self.sandbox
        if self.start_immediately is not None:
            out["startImmediately"] = self.start_immediately
        return out
