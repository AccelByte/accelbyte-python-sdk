# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeltemplatecontent_model import ModelTemplateContent


@dataclass(kw_only=True)
class ModelLocalization:
    """Notification template localization record for a specific language, including draft and publish timestamps."""

    last_draft_at: str
    """Timestamp when the template localization was last saved as a draft. Format: ISO 8601."""
    last_published_at: str
    """Timestamp when the template localization was last published. Format: ISO 8601."""
    template_content: ModelTemplateContent
    template_language: str
    """Language code for this localization, following IETF BCP 47."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelLocalization":
        return cls(
            last_draft_at=d.get("lastDraftAt"),
            last_published_at=d.get("lastPublishedAt"),
            template_content=ModelTemplateContent.from_dict(d["templateContent"])
            if d.get("templateContent")
            else None,
            template_language=d.get("templateLanguage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.last_draft_at is not None:
            out["lastDraftAt"] = self.last_draft_at
        if self.last_published_at is not None:
            out["lastPublishedAt"] = self.last_published_at
        if self.template_content is not None:
            out["templateContent"] = self.template_content.to_dict()
        if self.template_language is not None:
            out["templateLanguage"] = self.template_language
        return out
