# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCreateSubscriptionRequest:
    """Request to subscribe an app to async messaging topics."""

    topic_names: list[str]
    """List of topic names to subscribe to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCreateSubscriptionRequest":
        return cls(
            topic_names=d.get("topicNames", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.topic_names is not None:
            out["topicNames"] = self.topic_names
        return out
