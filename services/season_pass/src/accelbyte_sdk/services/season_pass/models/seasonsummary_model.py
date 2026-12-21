# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SeasonSummary:
    """A DTO object for season summary."""

    end: str
    """End date time"""
    id_: str
    """Unique identifier for the season."""
    name: str
    """Name, max length is 127"""
    namespace: str
    """Namespace the season belongs to."""
    pass_codes: list[str] | None = None
    """Season pass codes"""
    previous: SeasonSummary | None = None
    """Previous season, only present in some situation"""
    published_at: str | None = None
    """Season publication timestamp. Format: ISO 8601 (RFC 3339)."""
    start: str
    """Start date time"""
    status: str
    """Current status of the season. Valid values: DRAFT, PUBLISHED, RETIRED."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SeasonSummary":
        return cls(
            end=d.get("end"),
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            pass_codes=d.get("passCodes", []),
            previous=SeasonSummary.from_dict(d["previous"])
            if d.get("previous")
            else None,
            published_at=d.get("publishedAt"),
            start=d.get("start"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end is not None:
            out["end"] = self.end
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pass_codes is not None:
            out["passCodes"] = self.pass_codes
        if self.previous is not None:
            out["previous"] = self.previous.to_dict()
        if self.published_at is not None:
            out["publishedAt"] = self.published_at
        if self.start is not None:
            out["start"] = self.start
        if self.status is not None:
            out["status"] = self.status
        return out
