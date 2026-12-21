# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateContentShareCodeRequest:
    """Details for updating the share code of a content item."""

    share_code: str
    """New short alphanumeric code for sharing the content."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateContentShareCodeRequest":
        return cls(
            share_code=d.get("shareCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.share_code is not None:
            out["shareCode"] = self.share_code
        return out
