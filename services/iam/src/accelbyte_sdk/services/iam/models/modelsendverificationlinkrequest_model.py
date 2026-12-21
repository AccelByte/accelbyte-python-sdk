# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelSendVerificationLinkRequest:
    """Request to send a verification link to the user email address."""

    language_tag: str | None = None
    """BCP 47 language tag for the verification email locale."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSendVerificationLinkRequest":
        return cls(
            language_tag=d.get("languageTag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.language_tag is not None:
            out["languageTag"] = self.language_tag
        return out
