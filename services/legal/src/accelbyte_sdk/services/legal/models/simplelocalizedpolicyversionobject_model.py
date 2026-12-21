# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SimpleLocalizedPolicyVersionObject:
    """Simplified localized version of a policy, scoped to a specific locale."""

    created_at: str | None = None
    """Creation timestamp for the localized policy version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    id_: str
    """Unique identifier for the localized policy version."""
    is_default_selection: bool
    """Whether this localized version is the default selection for its locale."""
    locale_code: str
    """IETF BCP 47 locale code for this version."""
    published_date: str | None = None
    """Publication date for this localized version. Format: ISO 8601 (RFC 3339)."""
    status: str | None = None
    """Publication status of this localized policy version."""
    updated_at: str | None = None
    """Timestamp when the localized policy version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SimpleLocalizedPolicyVersionObject":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_default_selection=d.get("isDefaultSelection"),
            locale_code=d.get("localeCode"),
            published_date=d.get("publishedDate"),
            status=d.get("status"),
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
        if self.is_default_selection is not None:
            out["isDefaultSelection"] = self.is_default_selection
        if self.locale_code is not None:
            out["localeCode"] = self.locale_code
        if self.published_date is not None:
            out["publishedDate"] = self.published_date
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
