# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CampaignBatchNameChange:
    """A DTO object for changing campaign batch name."""

    new_name: str | None = None
    """New batch name, can contain special character, should not start or end with whitespaces, min. 3, max. 60 characters"""
    old_name: str | None = None
    """Old batch name"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CampaignBatchNameChange":
        return cls(
            new_name=d.get("newName"),
            old_name=d.get("oldName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.new_name is not None:
            out["newName"] = self.new_name
        if self.old_name is not None:
            out["oldName"] = self.old_name
        return out
