# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateScreenshot:
    """A single screenshot entry for update, including the screenshot ID and optional new caption."""

    description: str
    """Optional new caption or description for the screenshot."""
    screenshot_id: str
    """Unique identifier of the screenshot to update."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateScreenshot":
        return cls(
            description=d.get("description"),
            screenshot_id=d.get("screenshotId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.screenshot_id is not None:
            out["screenshotId"] = self.screenshot_id
        return out
