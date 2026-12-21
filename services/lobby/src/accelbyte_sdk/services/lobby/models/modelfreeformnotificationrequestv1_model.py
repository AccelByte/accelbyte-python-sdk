# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFreeFormNotificationRequestV1:
    """Request to send a freeform notification to all connected users in a namespace."""

    message: str
    """Free form message"""
    topic_name: str
    """Topic name used to target the notification."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFreeFormNotificationRequestV1":
        return cls(
            message=d.get("message"),
            topic_name=d.get("topicName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.message is not None:
            out["message"] = self.message
        if self.topic_name is not None:
            out["topicName"] = self.topic_name
        return out
