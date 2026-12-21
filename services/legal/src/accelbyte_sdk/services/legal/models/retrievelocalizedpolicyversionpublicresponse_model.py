# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .policyobject_model import PolicyObject
from .policyversionobject_model import PolicyVersionObject


@dataclass(kw_only=True)
class RetrieveLocalizedPolicyVersionPublicResponse:
    """Publicly accessible localized policy version with content and attachment details."""

    attachment_checksum: str | None = None
    """Checksum of the attached policy document for integrity verification."""
    attachment_location: str | None = None
    """URL or path to the attached policy document."""
    attachment_version_identifier: str | None = None
    """Version identifier for the policy document attachment."""
    base_policy_id: str | None = None
    """ID of the base policy this localized version belongs to."""
    base_urls: list[str] | None = None
    """List of base URLs for content delivery."""
    content_type: str | None = None
    """MIME content type for the policy."""
    created_at: str | None = None
    """Creation timestamp for this localized version. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """Human-readable description of the localized version."""
    id_: str
    """Unique identifier for the localized policy version."""
    is_hidden: bool | None = None
    """Whether to hide this localized version from public display."""
    locale_code: str
    """Locale code identifying the language and region of this version (e.g. en-US, id-ID)."""
    namespace: str
    """Namespace the localized policy version belongs to."""
    policy: PolicyObject
    policy_version: PolicyVersionObject
    tags: list[str] | None = None
    """Tags associated with this localized version."""
    updated_at: str | None = None
    """Timestamp when this localized version was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "RetrieveLocalizedPolicyVersionPublicResponse":
        return cls(
            attachment_checksum=d.get("attachmentChecksum"),
            attachment_location=d.get("attachmentLocation"),
            attachment_version_identifier=d.get("attachmentVersionIdentifier"),
            base_policy_id=d.get("basePolicyId"),
            base_urls=d.get("baseUrls", []),
            content_type=d.get("contentType"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            is_hidden=d.get("isHidden"),
            locale_code=d.get("localeCode"),
            namespace=d.get("namespace"),
            policy=PolicyObject.from_dict(d["policy"]) if d.get("policy") else None,
            policy_version=PolicyVersionObject.from_dict(d["policyVersion"])
            if d.get("policyVersion")
            else None,
            tags=d.get("tags", []),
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
        if self.base_policy_id is not None:
            out["basePolicyId"] = self.base_policy_id
        if self.base_urls is not None:
            out["baseUrls"] = self.base_urls
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        if self.locale_code is not None:
            out["localeCode"] = self.locale_code
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.policy is not None:
            out["policy"] = self.policy.to_dict()
        if self.policy_version is not None:
            out["policyVersion"] = self.policy_version.to_dict()
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
