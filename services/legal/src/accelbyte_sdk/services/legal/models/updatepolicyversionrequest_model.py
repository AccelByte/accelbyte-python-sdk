# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UpdatePolicyVersionRequest:
    """Fields to update on a policy version, including its description, display label, and commit status."""

    description: str
    display_version: str
    """Updated human-readable version label displayed to users."""
    is_committed: bool
    """Whether to commit this policy version and prevent further edits."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UpdatePolicyVersionRequest":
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
