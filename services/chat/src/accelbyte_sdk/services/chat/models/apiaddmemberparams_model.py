# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIAddMemberParams:
    """Parameters for adding a member to a topic."""

    is_admin: bool
    """Whether the member has admin privileges in the topic. Defaults to false when not specified."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIAddMemberParams":
        return cls(
            is_admin=d.get("isAdmin"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_admin is not None:
            out["isAdmin"] = self.is_admin
        return out
