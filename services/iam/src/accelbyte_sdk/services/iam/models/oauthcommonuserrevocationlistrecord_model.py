# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthcommonUserRevocationListRecord:
    """Record of a revoked user, including the revocation timestamp."""

    id_: str
    """Unique identifier for the revoked user."""
    revoked_at: str
    """User revocation timestamp, in ISO 8601 (RFC 3339) format."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthcommonUserRevocationListRecord":
        return cls(
            id_=d.get("id"),
            revoked_at=d.get("revoked_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.revoked_at is not None:
            out["revoked_at"] = self.revoked_at
        return out
