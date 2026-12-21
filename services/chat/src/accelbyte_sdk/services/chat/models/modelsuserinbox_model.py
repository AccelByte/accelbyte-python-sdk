# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserInbox:
    """A user's inbox record for a specific message."""

    keep: bool
    """Whether the user has marked this message to keep after expiry."""
    read_at: int
    """Unix timestamp (milliseconds) when the user read the message."""
    user_id: str
    """AccelByte user ID of the inbox owner."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserInbox":
        return cls(
            keep=d.get("keep"),
            read_at=d.get("readAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.keep is not None:
            out["keep"] = self.keep
        if self.read_at is not None:
            out["readAt"] = self.read_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
