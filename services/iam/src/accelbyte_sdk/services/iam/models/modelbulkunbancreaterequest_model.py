# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserunbancreaterequest_model import ModelUserUnbanCreateRequest


@dataclass(kw_only=True)
class ModelBulkUnbanCreateRequest:
    """Request to unban the specified users at once."""

    bans: list[ModelUserUnbanCreateRequest] | None = None
    """List of ban record IDs to remove."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelBulkUnbanCreateRequest":
        return cls(
            bans=[
                ModelUserUnbanCreateRequest.from_dict(x) for x in d.get("bans") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bans is not None:
            out["bans"] = [x.to_dict() for x in self.bans]
        return out
