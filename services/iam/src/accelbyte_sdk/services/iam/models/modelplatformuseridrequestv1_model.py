# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformUserIDRequestV1:
    """Request containing platform user IDs to look up."""

    platform_user_ids: list[str]
    """Platform user IDs to resolve."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformUserIDRequestV1":
        return cls(
            platform_user_ids=d.get("platformUserIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_user_ids is not None:
            out["platformUserIds"] = self.platform_user_ids
        return out
