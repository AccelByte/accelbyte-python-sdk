# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APISendChatParams:
    """Parameters for sending a system message to a topic."""

    message: str
    """Text content of the message."""
    metadata: list[int]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APISendChatParams":
        return cls(
            message=d.get("message"),
            metadata=d.get("metadata", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message is not None:
            out["message"] = self.message
        if self.metadata is not None:
            out["metadata"] = self.metadata
        return out
