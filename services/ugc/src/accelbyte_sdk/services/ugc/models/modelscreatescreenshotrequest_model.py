# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelscreatescreenshotrequestitem_model import ModelsCreateScreenshotRequestItem


@dataclass(kw_only=True)
class ModelsCreateScreenshotRequest:
    """Details for uploading screenshots associated with content."""

    screenshots: list[ModelsCreateScreenshotRequestItem]
    """List of screenshot entries to upload."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreateScreenshotRequest":
        return cls(
            screenshots=[
                ModelsCreateScreenshotRequestItem.from_dict(x)
                for x in d.get("screenshots") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.screenshots is not None:
            out["screenshots"] = [x.to_dict() for x in self.screenshots]
        return out
