# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsContributorResponse:
    """Contribution details for a user's progress toward a global achievement."""

    achievement_code: str
    """Unique code for the contributed global achievement."""
    contributed_value: float
    """Amount of progress the user has contributed to the global achievement."""
    created_at: str
    """Timestamp marking contribution record creation. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier for the contribution record."""
    namespace: str
    """Namespace the contribution belongs to."""
    updated_at: str | None = None
    """Timestamp when the contribution record was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """Unique identifier for the contributing user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContributorResponse":
        return cls(
            achievement_code=d.get("achievementCode"),
            contributed_value=d.get("contributedValue"),
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievement_code is not None:
            out["achievementCode"] = self.achievement_code
        if self.contributed_value is not None:
            out["contributedValue"] = self.contributed_value
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
