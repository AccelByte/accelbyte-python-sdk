# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPublicInviteUserRequest:
    """Request to invite a user to a namespace by email."""

    additional_data: str | None = None
    """Optional extra data attached to the invitation."""
    email_address: str
    """Email address of the user to invite."""
    language_tag: str | None = None
    """BCP 47 language tag for the invitation email locale."""
    namespace: str
    """Namespace to invite the user into."""
    namespace_display_name: str
    """Human-readable namespace name shown in the invitation email."""
    verification_method: str | None = None
    """How the invitee proves the email address. link (default): the invitation email carries an acceptance link. code: a registration verification code is emailed instead, to be verified with PublicVerifyRegistrationCode."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPublicInviteUserRequest":
        return cls(
            additional_data=d.get("additionalData"),
            email_address=d.get("emailAddress"),
            language_tag=d.get("languageTag"),
            namespace=d.get("namespace"),
            namespace_display_name=d.get("namespaceDisplayName"),
            verification_method=d.get("verificationMethod"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.namespace_display_name is not None:
            out["namespaceDisplayName"] = self.namespace_display_name
        if self.verification_method is not None:
            out["verificationMethod"] = self.verification_method
        return out
