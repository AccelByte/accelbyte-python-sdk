# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetGroupListRequest:
    """Request body for retrieving a list of groups by their IDs."""

    group_i_ds: list[str]
    """List of group IDs to retrieve."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetGroupListRequest":
        return cls(
            group_i_ds=d.get("groupIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_i_ds is not None:
            out["groupIDs"] = self.group_i_ds
        return out
