# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCreateTemplateRequest:
    """Request to create a new notification template with content, language, and identifier."""

    template_content: str
    """Template content, use handle bar {{key}} for replaceable context"""
    template_language: str
    """Template language, follows IETF BCP 47 standard"""
    template_slug: str
    """Template identifier; accepts only alphabetic characters and hyphens."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCreateTemplateRequest":
        return cls(
            template_content=d.get("templateContent"),
            template_language=d.get("templateLanguage"),
            template_slug=d.get("templateSlug"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.template_content is not None:
            out["templateContent"] = self.template_content
        if self.template_language is not None:
            out["templateLanguage"] = self.template_language
        if self.template_slug is not None:
            out["templateSlug"] = self.template_slug
        return out
