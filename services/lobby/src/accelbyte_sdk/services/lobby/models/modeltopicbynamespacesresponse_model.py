# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelnotificationtopicresponse_model import ModelNotificationTopicResponse


@dataclass(kw_only=True)
class ModelTopicByNamespacesResponse:
    """Paginated list of notification topics in a namespace."""

    first: str
    """URL for the first page of results."""
    last: str
    """URL for the last page of results."""
    next_: str
    """URL for the next page of results."""
    previous: str
    """URL for the previous page of results."""
    topics: list[ModelNotificationTopicResponse]
    """List of notification topic records."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelTopicByNamespacesResponse":
        return cls(
            first=d.get("first"),
            last=d.get("last"),
            next_=d.get("next"),
            previous=d.get("previous"),
            topics=[
                ModelNotificationTopicResponse.from_dict(x)
                for x in d.get("topics") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.first is not None:
            out["first"] = self.first
        if self.last is not None:
            out["last"] = self.last
        if self.next_ is not None:
            out["next"] = self.next_
        if self.previous is not None:
            out["previous"] = self.previous
        if self.topics is not None:
            out["topics"] = [x.to_dict() for x in self.topics]
        return out
