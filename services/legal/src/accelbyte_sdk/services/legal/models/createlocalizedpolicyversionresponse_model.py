# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreateLocalizedPolicyVersionResponse:
    """Newly created localized policy version details."""

    created_at: str | None = None
    """Creation timestamp for the localized version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the localized version."""
    id_: str
    """Unique identifier for the localized policy version."""
    locale_code: str | None = None
    """Locale code identifying the language and region of this version (e.g. en-US, id-ID)."""
    updated_at: str | None = None
    """Timestamp when the localized version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreateLocalizedPolicyVersionResponse":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            locale_code=d.get("localeCode"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.locale_code is not None:
            out["localeCode"] = self.locale_code
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
