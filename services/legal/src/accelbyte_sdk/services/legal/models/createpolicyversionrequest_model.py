# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreatePolicyVersionRequest:
    """Request body for creating a new version of a policy."""

    description: str | None = None
    """Human-readable description of this policy version."""
    display_version: str | None = None
    """Display label for this version shown to users (e.g. 1.0, 2024-Q1)."""
    is_committed: bool | None = None
    """Whether this version is in the committed state and no longer accepts edits."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreatePolicyVersionRequest":
        return cls(
            description=d.get("description"),
            display_version=d.get("displayVersion"),
            is_committed=d.get("isCommitted"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.display_version is not None:
            out["displayVersion"] = self.display_version
        if self.is_committed is not None:
            out["isCommitted"] = self.is_committed
        return out
