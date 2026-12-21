# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UpdateLocalizedPolicyVersionRequest:
    """Fields to update on a localized policy version, including its content and attachment details."""

    attachment_checksum: str | None = None
    """Checksum of the policy attachment for integrity verification."""
    attachment_location: str | None = None
    """Storage location URL of the policy attachment."""
    attachment_version_identifier: str | None = None
    """Version identifier for the attachment, used to track specific attachment revisions."""
    content_type: str | None = None
    """MIME content type for the policy."""
    description: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UpdateLocalizedPolicyVersionRequest":
        return cls(
            attachment_checksum=d.get("attachmentChecksum"),
            attachment_location=d.get("attachmentLocation"),
            attachment_version_identifier=d.get("attachmentVersionIdentifier"),
            content_type=d.get("contentType"),
            description=d.get("description"),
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
        if self.description is not None:
            out["description"] = self.description
        return out
