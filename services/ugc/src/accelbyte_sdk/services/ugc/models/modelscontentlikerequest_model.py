# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsContentLikeRequest:
    """Like or unlike status update for a content entry."""

    like_status: bool
    """Whether to like the content. Set to true to like, false to unlike."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentLikeRequest":
        return cls(
            like_status=d.get("likeStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.like_status is not None:
            out["likeStatus"] = self.like_status
        return out
