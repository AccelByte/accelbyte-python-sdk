# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNotificationWithTemplateRequest:
    """Request to send a templated notification to a party or user."""

    template_context: dict[str, str]
    """Key-value map providing values for each template variable in the template."""
    template_language: str
    """Language code of the template localization to use, following IETF BCP 47."""
    template_slug: str
    """Identifier of the template to use. Publish the template before use."""
    topic: str
    """Topic name used to target the notification."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNotificationWithTemplateRequest":
        return cls(
            template_context=d.get("templateContext"),
            template_language=d.get("templateLanguage"),
            template_slug=d.get("templateSlug"),
            topic=d.get("topic"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.template_context is not None:
            out["templateContext"] = self.template_context
        if self.template_language is not None:
            out["templateLanguage"] = self.template_language
        if self.template_slug is not None:
            out["templateSlug"] = self.template_slug
        if self.topic is not None:
            out["topic"] = self.topic
        return out
