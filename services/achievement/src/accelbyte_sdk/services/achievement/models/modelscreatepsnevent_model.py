# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspsnevent_model import ModelsPSNEvent


@dataclass(kw_only=True)
class ModelsCreatePSNEvent:
    """PSN event data linked to a game user and third-party user account."""

    events: list[ModelsPSNEvent]
    """PSN events to submit for the user."""
    third_party_user_id: str
    """Third-party user identifier associated with the PSN account."""
    user_id: str
    """Unique identifier for the game user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCreatePSNEvent":
        return cls(
            events=[ModelsPSNEvent.from_dict(x) for x in d.get("events") or []],
            third_party_user_id=d.get("thirdPartyUserId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.events is not None:
            out["events"] = [x.to_dict() for x in self.events]
        if self.third_party_user_id is not None:
            out["thirdPartyUserId"] = self.third_party_user_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
