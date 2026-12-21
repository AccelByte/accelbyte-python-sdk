# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserFollowRequest:
    """Details for following or unfollowing a creator."""

    follow_status: bool
    """Whether to follow (true) or unfollow (false) the creator."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserFollowRequest":
        return cls(
            follow_status=d.get("followStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.follow_status is not None:
            out["followStatus"] = self.follow_status
        return out
