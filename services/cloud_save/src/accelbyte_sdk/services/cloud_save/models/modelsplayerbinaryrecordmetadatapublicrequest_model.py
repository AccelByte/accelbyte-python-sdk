# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPlayerBinaryRecordMetadataPublicRequest:
    """Request body for updating the public visibility of a player binary record."""

    is_public: bool | None = None
    """Whether the record is publicly readable by other users."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsPlayerBinaryRecordMetadataPublicRequest":
        return cls(
            is_public=d.get("is_public"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_public is not None:
            out["is_public"] = self.is_public
        return out
