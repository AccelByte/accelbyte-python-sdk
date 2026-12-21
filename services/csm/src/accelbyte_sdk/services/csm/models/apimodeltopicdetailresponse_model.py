# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodeltopicsubscription_model import ApimodelTopicSubscription


@dataclass(kw_only=True)
class ApimodelTopicDetailResponse:
    """Detailed information about an async messaging topic."""

    description: str | None = None
    """Human-readable description of the topic."""
    game_name: str
    """Game namespace the topic belongs to."""
    id_: str
    """Unique identifier of the topic."""
    region: str
    """Cloud region where the topic is hosted."""
    studio_name: str
    """Studio namespace the topic belongs to."""
    subscribers: list[ApimodelTopicSubscription] | None = None
    """List of app queues subscribed to this topic."""
    topic_arn: str
    """Amazon Resource Name (ARN) of the topic."""
    topic_name: str
    """Fully qualified name of the messaging topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelTopicDetailResponse":
        return cls(
            description=d.get("description"),
            game_name=d.get("gameName"),
            id_=d.get("id"),
            region=d.get("region"),
            studio_name=d.get("studioName"),
            subscribers=[
                ApimodelTopicSubscription.from_dict(x)
                for x in d.get("subscribers") or []
            ],
            topic_arn=d.get("topicArn"),
            topic_name=d.get("topicName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.game_name is not None:
            out["gameName"] = self.game_name
        if self.id_ is not None:
            out["id"] = self.id_
        if self.region is not None:
            out["region"] = self.region
        if self.studio_name is not None:
            out["studioName"] = self.studio_name
        if self.subscribers is not None:
            out["subscribers"] = [x.to_dict() for x in self.subscribers]
        if self.topic_arn is not None:
            out["topicArn"] = self.topic_arn
        if self.topic_name is not None:
            out["topicName"] = self.topic_name
        return out
