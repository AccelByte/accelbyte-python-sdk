# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpdateTopicRequest:
    """Request to update the description of a notification topic."""

    description: str
    """Topic description"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpdateTopicRequest":
        return cls(
            description=d.get("description"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        return out
