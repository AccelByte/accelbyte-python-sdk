# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAddDownloadCountResponse:
    """Download count increment result for a content entry."""

    content_id: str
    """Unique identifier for the content."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAddDownloadCountResponse":
        return cls(
            content_id=d.get("contentId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_id is not None:
            out["contentId"] = self.content_id
        return out
