# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsApproveStagingContentRequest:
    """Staging content approval or rejection details."""

    approved: bool
    """Whether to approve the staging content. Defaults to false when not specified."""
    note: str | None = None
    """Review note or reason for the approval or rejection decision."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsApproveStagingContentRequest":
        return cls(
            approved=d.get("approved"),
            note=d.get("note"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.approved is not None:
            out["approved"] = self.approved
        if self.note is not None:
            out["note"] = self.note
        return out
