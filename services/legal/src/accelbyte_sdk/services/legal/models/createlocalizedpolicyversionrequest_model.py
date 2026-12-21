# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreateLocalizedPolicyVersionRequest:
    """Request body for creating a localized version of a policy."""

    content_type: str | None = None
    """MIME content type for the policy."""
    description: str | None = None
    """Human-readable description of the localized version."""
    locale_code: str | None = None
    """Locale code identifying the language and region of this version (e.g. en-US, id-ID)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreateLocalizedPolicyVersionRequest":
        return cls(
            content_type=d.get("contentType"),
            description=d.get("description"),
            locale_code=d.get("localeCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_type is not None:
            out["contentType"] = self.content_type
        if self.description is not None:
            out["description"] = self.description
        if self.locale_code is not None:
            out["localeCode"] = self.locale_code
        return out
