# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelForgotPasswordWithoutNamespaceRequest:
    """Request to send a password reset email without specifying a namespace."""

    client_id: str | None = None
    """OAuth client ID identifying the application making the request."""
    email_address: str
    """Email address to send the password reset link to."""
    language_tag: str | None = None
    """Language tag for the reset email content."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelForgotPasswordWithoutNamespaceRequest":
        return cls(
            client_id=d.get("clientId"),
            email_address=d.get("emailAddress"),
            language_tag=d.get("languageTag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        return out
