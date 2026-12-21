# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelTemplateContent:
    """Draft and published content versions of a notification template localization."""

    draft: str
    """Draft content of the template, not yet published."""
    published: str
    """Published content of the template currently in use."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTemplateContent":
        return cls(
            draft=d.get("draft"),
            published=d.get("published"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.draft is not None:
            out["draft"] = self.draft
        if self.published is not None:
            out["published"] = self.published
        return out
