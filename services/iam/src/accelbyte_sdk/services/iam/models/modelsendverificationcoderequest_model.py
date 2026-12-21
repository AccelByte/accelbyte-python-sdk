# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelSendVerificationCodeRequest:
    """Request to send a verification code to the user email address."""

    client_id: str | None = None
    """OAuth client ID of the login website. Optional. When forwarding the code request: the login website of the client's studio is used when the upgrade token is not found or expired. For a forgot password code: the client tells the login website of the link only when it is of the publisher or of the user's own studio, otherwise the website of the user's namespace is used."""
    context: str | None = None
    """Purpose of the verification code, used to select the email template."""
    email_address: str
    """Email address to send the verification code to."""
    language_tag: str | None = None
    """BCP 47 language tag for the verification email locale."""
    upgrade_token: str | None = None
    """Required when forwarding the code request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSendVerificationCodeRequest":
        return cls(
            client_id=d.get("clientId"),
            context=d.get("context"),
            email_address=d.get("emailAddress"),
            language_tag=d.get("languageTag"),
            upgrade_token=d.get("upgradeToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.context is not None:
            out["context"] = self.context
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.upgrade_token is not None:
            out["upgradeToken"] = self.upgrade_token
        return out
