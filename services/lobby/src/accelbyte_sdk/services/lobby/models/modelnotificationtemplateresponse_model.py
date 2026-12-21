# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modellocalization_model import ModelLocalization


@dataclass(kw_only=True)
class ModelNotificationTemplateResponse:
    """Notification template with its localizations grouped by slug."""

    template_localizations: list[ModelLocalization]
    """List of localizations for this template, one per language."""
    template_slug: str
    """Unique identifier for the template."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNotificationTemplateResponse":
        return cls(
            template_localizations=[
                ModelLocalization.from_dict(x)
                for x in d.get("templateLocalizations") or []
            ],
            template_slug=d.get("templateSlug"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.template_localizations is not None:
            out["templateLocalizations"] = [
                x.to_dict() for x in self.template_localizations
            ]
        if self.template_slug is not None:
            out["templateSlug"] = self.template_slug
        return out
