# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCreateKeyValueCredentialResponse:
    created_at: str
    """Timestamp when the credential was created. Format: ISO 8601 (RFC 3339)."""
    owner: str
    """Owner of the credential."""
    recommended_max_age_days: int
    """Recommended maximum age of the credential, in days, before rotation."""
    username: str
    """Username for the credential."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCreateKeyValueCredentialResponse":
        return cls(
            created_at=d.get("createdAt"),
            owner=d.get("owner"),
            recommended_max_age_days=d.get("recommendedMaxAgeDays"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.owner is not None:
            out["owner"] = self.owner
        if self.recommended_max_age_days is not None:
            out["recommendedMaxAgeDays"] = self.recommended_max_age_days
        if self.username is not None:
            out["username"] = self.username
        return out
