# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgamesession_model import ModelsGameSession


@dataclass(kw_only=True)
class ApimodelsHistory:
    event_name: str
    payload: ModelsGameSession
    requester_client_id: str | None = None
    requester_user_id: str | None = None
    timestamp: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsHistory":
        return cls(
            event_name=d.get("eventName"),
            payload=ModelsGameSession.from_dict(d["payload"])
            if d.get("payload")
            else None,
            requester_client_id=d.get("requesterClientID"),
            requester_user_id=d.get("requesterUserID"),
            timestamp=d.get("timestamp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.event_name is not None:
            out["eventName"] = self.event_name
        if self.payload is not None:
            out["payload"] = self.payload.to_dict()
        if self.requester_client_id is not None:
            out["requesterClientID"] = self.requester_client_id
        if self.requester_user_id is not None:
            out["requesterUserID"] = self.requester_user_id
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        return out
