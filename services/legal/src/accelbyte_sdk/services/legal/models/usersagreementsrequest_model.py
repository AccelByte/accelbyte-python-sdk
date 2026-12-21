# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UsersAgreementsRequest:
    """A DTO object for retrieving agreements of multi users"""

    current_published_only: bool | None = None
    """If true, the result will only include the status of current published policies, default: false"""
    user_ids: list[str]
    """User ids, min size: 1, max size: 100"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UsersAgreementsRequest":
        return cls(
            current_published_only=d.get("currentPublishedOnly"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_published_only is not None:
            out["currentPublishedOnly"] = self.current_published_only
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
