# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetBulkAllPlayerBlockedUsersResponse:
    """Map of user IDs to their respective blocked player lists."""

    data: dict[str, Any]
    """Map of user ID to list of blocked player records."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelsGetBulkAllPlayerBlockedUsersResponse":
        return cls(
            data=d.get("data"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data
        return out
