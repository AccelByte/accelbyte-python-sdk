# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelVerifyRegistrationCode:
    """Registration verification code and the associated email address."""

    code: str
    """Verification code to confirm registration."""
    email_address: str
    """Email address associated with the registration request."""
    namespace: str | None = None
    """Studio namespace of a pending invitation created with verificationMethod code. When set, a valid code returns that invitation's ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelVerifyRegistrationCode":
        return cls(
            code=d.get("code"),
            email_address=d.get("emailAddress"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
