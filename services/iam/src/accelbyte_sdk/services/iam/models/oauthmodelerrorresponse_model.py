# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .oauthmodelloginqueueticketresponse_model import OauthmodelLoginQueueTicketResponse
from .oauthmodeluserban_model import OauthmodelUserBan


@dataclass(kw_only=True)
class OauthmodelErrorResponse:
    """OAuth error response containing error details, MFA state, and platform linking information."""

    client_id: str | None = None
    """OAuth client ID."""
    default_factor: str | None = None
    """Default MFA factor configured for the user."""
    email: str | None = None
    """Email address associated with the account, used for MFA or linking flows."""
    error: str
    """OAuth error code (e.g., invalid_grant, access_denied)."""
    error_description: str | None = None
    """Human-readable description of the error."""
    error_uri: str | None = None
    """URI identifying a page with more information about the error."""
    factors: list[str] | None = None
    """List of available MFA factors for the user."""
    linking_token: str | None = None
    """Token used to complete a platform account linking flow."""
    login_queue_ticket: OauthmodelLoginQueueTicketResponse | None = None
    message_variables: dict[str, str] | None = None
    """Key-value variables for constructing the error message."""
    mfa_token: str | None = None
    """MFA session token required to complete multi-factor authentication."""
    platform_id: str | None = None
    """Third-party platform identifier."""
    remaining_backup_code_count: int | None = None
    """Number of backup codes remaining for MFA recovery."""
    user_ban: OauthmodelUserBan | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelErrorResponse":
        return cls(
            client_id=d.get("clientId"),
            default_factor=d.get("default_factor"),
            email=d.get("email"),
            error=d.get("error"),
            error_description=d.get("error_description"),
            error_uri=d.get("error_uri"),
            factors=d.get("factors", []),
            linking_token=d.get("linkingToken"),
            login_queue_ticket=OauthmodelLoginQueueTicketResponse.from_dict(
                d["login_queue_ticket"]
            )
            if d.get("login_queue_ticket")
            else None,
            message_variables=d.get("messageVariables"),
            mfa_token=d.get("mfa_token"),
            platform_id=d.get("platformId"),
            remaining_backup_code_count=d.get("remainingBackupCodeCount"),
            user_ban=OauthmodelUserBan.from_dict(d["userBan"])
            if d.get("userBan")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.default_factor is not None:
            out["default_factor"] = self.default_factor
        if self.email is not None:
            out["email"] = self.email
        if self.error is not None:
            out["error"] = self.error
        if self.error_description is not None:
            out["error_description"] = self.error_description
        if self.error_uri is not None:
            out["error_uri"] = self.error_uri
        if self.factors is not None:
            out["factors"] = self.factors
        if self.linking_token is not None:
            out["linkingToken"] = self.linking_token
        if self.login_queue_ticket is not None:
            out["login_queue_ticket"] = self.login_queue_ticket.to_dict()
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables
        if self.mfa_token is not None:
            out["mfa_token"] = self.mfa_token
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.remaining_backup_code_count is not None:
            out["remainingBackupCodeCount"] = self.remaining_backup_code_count
        if self.user_ban is not None:
            out["userBan"] = self.user_ban.to_dict()
        return out
