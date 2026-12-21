# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetListTopicKafkaResponse:
    """List of Kafka topic names used by the inbox system."""

    topic_name: list[str]
    """List of Kafka topic names."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetListTopicKafkaResponse":
        return cls(
            topic_name=d.get("topicName", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_name is not None:
            out["topicName"] = self.topic_name
        return out
