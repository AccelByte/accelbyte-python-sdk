# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsupdatescreenshot_model import ModelsUpdateScreenshot


@dataclass(kw_only=True)
class ModelsUpdateScreenshotResponse:
    """Response returned after successfully updating content screenshots."""

    screenshots: list[ModelsUpdateScreenshot]
    """List of updated screenshot entries with their metadata."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateScreenshotResponse":
        return cls(
            screenshots=[
                ModelsUpdateScreenshot.from_dict(x) for x in d.get("screenshots") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.screenshots is not None:
            out["screenshots"] = [x.to_dict() for x in self.screenshots]
        return out
