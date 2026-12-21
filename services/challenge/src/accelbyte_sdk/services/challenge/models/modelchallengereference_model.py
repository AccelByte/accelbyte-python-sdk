# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelChallengeReference:
    """Reference linking an ecommerce item to a specific challenge goal."""

    challenge_code: str
    """Unique code identifying the challenge."""
    goal_code: str
    """Unique code identifying the goal within the challenge."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelChallengeReference":
        return cls(
            challenge_code=d.get("challengeCode"),
            goal_code=d.get("goalCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.challenge_code is not None:
            out["challengeCode"] = self.challenge_code
        if self.goal_code is not None:
            out["goalCode"] = self.goal_code
        return out
