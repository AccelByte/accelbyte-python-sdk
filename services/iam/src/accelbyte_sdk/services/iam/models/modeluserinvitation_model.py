# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonnamespacerole_model import AccountcommonNamespaceRole


@dataclass(kw_only=True)
class ModelUserInvitation:
    """Namespace invitation details sent to a user."""

    acceptance_link: str | None = None
    """URL the invitee follows to accept the invitation."""
    additional_data: str | None = None
    """Optional extra data attached to the invitation."""
    created_at: str
    """Invitation creation timestamp, in ISO 8601 (RFC 3339) format."""
    email: str
    """Email address of the invited user."""
    expired_at: str
    """Timestamp when the invitation expires. Format: ISO 8601 (RFC 3339)."""
    id_: str | None = None
    """Unique identifier for the invitation."""
    is_new_studio: bool | None = None
    """Whether this invitation creates a new studio namespace."""
    language_tag: str | None = None
    """BCP 47 language tag for the invitation email locale."""
    namespace: str | None = None
    """Namespace of the invitation."""
    namespace_display_name: str | None = None
    """Human-readable namespace name shown in the invitation email."""
    platform_id: str | None = None
    """Platform of the account that created the invitation through platform sign up. Such an invitation can only be accepted with that platform account."""
    platform_user_id: str | None = None
    """User ID on the platform of the account that created the invitation through platform sign up."""
    roles: list[AccountcommonNamespaceRole]
    """Roles to assign to the user upon accepting the invitation."""
    studio_namespace: str | None = None
    """Studio namespace associated with the invitation."""
    verification_method: str | None = None
    """How the invitee proves the email address: code, or empty for the acceptance link."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserInvitation":
        return cls(
            acceptance_link=d.get("acceptanceLink"),
            additional_data=d.get("additionalData"),
            created_at=d.get("createdAt"),
            email=d.get("email"),
            expired_at=d.get("expiredAt"),
            id_=d.get("id"),
            is_new_studio=d.get("isNewStudio"),
            language_tag=d.get("languageTag"),
            namespace=d.get("namespace"),
            namespace_display_name=d.get("namespaceDisplayName"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
            roles=[
                AccountcommonNamespaceRole.from_dict(x) for x in d.get("roles") or []
            ],
            studio_namespace=d.get("studioNamespace"),
            verification_method=d.get("verificationMethod"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acceptance_link is not None:
            out["acceptanceLink"] = self.acceptance_link
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.email is not None:
            out["email"] = self.email
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_new_studio is not None:
            out["isNewStudio"] = self.is_new_studio
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.namespace_display_name is not None:
            out["namespaceDisplayName"] = self.namespace_display_name
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.roles is not None:
            out["roles"] = [x.to_dict() for x in self.roles]
        if self.studio_namespace is not None:
            out["studioNamespace"] = self.studio_namespace
        if self.verification_method is not None:
            out["verificationMethod"] = self.verification_method
        return out
