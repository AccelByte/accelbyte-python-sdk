# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelGetBulkUserBansRequest:
    """Request to retrieve ban records for the specified users."""

    bulk_user_id: list[str]
    """List of user IDs to retrieve ban records for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetBulkUserBansRequest":
        return cls(
            bulk_user_id=d.get("bulkUserId", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bulk_user_id is not None:
            out["bulkUserId"] = self.bulk_user_id
        return out
