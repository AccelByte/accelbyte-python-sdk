# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPlayerBinaryRecordMetadataRequest:
    """Request body for updating player binary record metadata."""

    is_public: bool | None = None
    """Whether the record is publicly readable by other users."""
    set_by: str | None = None
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    tags: list[str] | None = None
    """Tagging for player binary record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPlayerBinaryRecordMetadataRequest":
        return cls(
            is_public=d.get("is_public"),
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_public is not None:
            out["is_public"] = self.is_public
        if self.set_by is not None:
            out["set_by"] = self.set_by
        if self.tags is not None:
            out["tags"] = self.tags
        return out
