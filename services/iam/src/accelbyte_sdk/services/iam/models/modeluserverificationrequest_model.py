# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserVerificationRequest:
    """Verification code submission for confirming a user contact method (v3)."""

    code: str
    """Verification code sent to the contact method."""
    contact_type: str
    """Contact method to verify. Valid values: email, phone."""
    language_tag: str | None = None
    """BCP 47 language tag for localizing the verification message."""
    validate_only: bool | None = None
    """Whether to check the code without applying the verification."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserVerificationRequest":
        return cls(
            code=d.get("code"),
            contact_type=d.get("contactType"),
            language_tag=d.get("languageTag"),
            validate_only=d.get("validateOnly"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.contact_type is not None:
            out["contactType"] = self.contact_type
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        if self.validate_only is not None:
            out["validateOnly"] = self.validate_only
        return out
