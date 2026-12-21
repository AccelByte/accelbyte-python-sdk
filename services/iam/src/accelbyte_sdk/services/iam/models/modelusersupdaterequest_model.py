# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserbulkupdaterequest_model import ModelUserBulkUpdateRequest


@dataclass(kw_only=True)
class ModelUsersUpdateRequest:
    """Batch update request containing a list of user IDs to update."""

    update_request: ModelUserBulkUpdateRequest
    user_ids: list[str]
    """List of user IDs to include in the batch update."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUsersUpdateRequest":
        return cls(
            update_request=ModelUserBulkUpdateRequest.from_dict(d["updateRequest"])
            if d.get("updateRequest")
            else None,
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.update_request is not None:
            out["updateRequest"] = self.update_request.to_dict()
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
