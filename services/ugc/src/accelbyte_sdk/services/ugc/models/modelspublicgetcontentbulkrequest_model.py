# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPublicGetContentBulkRequest:
    """Details for bulk-fetching public content by content IDs."""

    content_ids: list[str]
    """List of content IDs to retrieve."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPublicGetContentBulkRequest":
        return cls(
            content_ids=d.get("contentIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_ids is not None:
            out["contentIds"] = self.content_ids
        return out
