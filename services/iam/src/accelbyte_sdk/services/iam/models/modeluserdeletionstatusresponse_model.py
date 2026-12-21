# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserDeletionStatusResponse:
    """Deletion scheduling status for a user account."""

    deletion_status: bool
    """Whether the account is pending deletion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserDeletionStatusResponse":
        return cls(
            deletion_status=d.get("deletionStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deletion_status is not None:
            out["deletionStatus"] = self.deletion_status
        return out
