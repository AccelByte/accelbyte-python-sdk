# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserBulkUpdateRequest:
    """Request to bulk-update a setting for the specified users."""

    skip_login_queue: bool
    """Whether to bypass the login queue for these users."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserBulkUpdateRequest":
        return cls(
            skip_login_queue=d.get("skipLoginQueue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.skip_login_queue is not None:
            out["skipLoginQueue"] = self.skip_login_queue
        return out
