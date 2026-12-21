# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpgradeHeadlessAccountV3Request:
    """Request to upgrade a headless account by adding an email and password."""

    email_address: str
    """New email address"""
    password: str
    """New password"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpgradeHeadlessAccountV3Request":
        return cls(
            email_address=d.get("emailAddress"),
            password=d.get("password"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.password is not None:
            out["password"] = self.password
        return out
