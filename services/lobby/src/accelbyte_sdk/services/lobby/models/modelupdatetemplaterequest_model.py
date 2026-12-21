# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpdateTemplateRequest:
    """Request to update the content of a notification template localization."""

    template_content: str
    """New template content, using handlebar syntax for dynamic values."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpdateTemplateRequest":
        return cls(
            template_content=d.get("templateContent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.template_content is not None:
            out["templateContent"] = self.template_content
        return out
