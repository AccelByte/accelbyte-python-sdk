# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UpdateLocalizedPolicyVersionResponse:
    """Updated localized policy version details, including content type, attachment information, and locale."""

    attachment_checksum: str | None = None
    """Checksum of the policy attachment for integrity verification."""
    attachment_location: str | None = None
    """Storage location URL of the policy attachment."""
    attachment_version_identifier: str | None = None
    """Version identifier for the attachment, used to track specific attachment revisions."""
    content_type: str | None = None
    """MIME content type for the policy."""
    created_at: str | None = None
    """Creation timestamp for the localized policy version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    id_: str
    """Unique identifier for the localized policy version."""
    locale_code: str | None = None
    """IETF BCP 47 locale code for this version."""
    updated_at: str | None = None
    """Timestamp when the localized policy version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UpdateLocalizedPolicyVersionResponse":
        return cls(
            attachment_checksum=d.get("attachmentChecksum"),
            attachment_location=d.get("attachmentLocation"),
            attachment_version_identifier=d.get("attachmentVersionIdentifier"),
            content_type=d.get("contentType"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            locale_code=d.get("localeCode"),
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
        if self.locale_code is not None:
            out["localeCode"] = self.locale_code
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
