# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LocalizedPolicyVersionObject:
    """Localized version of a policy containing locale-specific content and metadata."""

    attachment_checksum: str | None = None
    """Checksum of the attached policy document for integrity verification."""
    attachment_location: str | None = None
    """URL or path to the attached policy document."""
    attachment_version_identifier: str | None = None
    """Version identifier for the policy document attachment."""
    content_type: str | None = None
    """MIME content type for the policy."""
    created_at: str | None = None
    """Creation timestamp for this localized version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the localized version."""
    id_: str
    """Unique identifier for the localized policy version."""
    is_default_selection: bool
    """Whether this is the default localized version for its locale."""
    locale_code: str
    """Locale code identifying the language and region of this version (e.g. en-US, id-ID)."""
    published_date: str | None = None
    """Publication date for this localized version. Format: ISO 8601 (RFC 3339)."""
    status: str | None = None
    """Publication status of this localized version."""
    updated_at: str | None = None
    """Timestamp when this localized version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LocalizedPolicyVersionObject":
        return cls(
            attachment_checksum=d.get("attachmentChecksum"),
            attachment_location=d.get("attachmentLocation"),
            attachment_version_identifier=d.get("attachmentVersionIdentifier"),
            content_type=d.get("contentType"),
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
        if self.attachment_checksum is not None:
            out["attachmentChecksum"] = self.attachment_checksum
        if self.attachment_location is not None:
            out["attachmentLocation"] = self.attachment_location
        if self.attachment_version_identifier is not None:
            out["attachmentVersionIdentifier"] = self.attachment_version_identifier
        if self.content_type is not None:
            out["contentType"] = self.content_type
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
