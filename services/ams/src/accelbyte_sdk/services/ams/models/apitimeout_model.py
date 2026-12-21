# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APITimeout:
    """Contains fleet timeout configuration.  Fields accept duration strings (e.g. '30s', '1h30m'), an integer number of seconds."""

    claim: int | None = None
    """Time clients have to claim the dedicated server after creation, for example `4h`."""
    creation: int | None = None
    """Time allowed for the DS to become ready, for example '30s'."""
    drain: int | None = None
    """Time allowed for the DS to drain gracefully after a drain signal before termination, for example '30s'."""
    session: int | None = None
    """Time the game session can run, for example `1h30m`."""
    unresponsive: int | None = None
    """Time allowed for the DS to remain unresponsive before termination, for example '1m'."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APITimeout":
        return cls(
            claim=d.get("claim"),
            creation=d.get("creation"),
            drain=d.get("drain"),
            session=d.get("session"),
            unresponsive=d.get("unresponsive"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.claim is not None:
            out["claim"] = self.claim
        if self.creation is not None:
            out["creation"] = self.creation
        if self.drain is not None:
            out["drain"] = self.drain
        if self.session is not None:
            out["session"] = self.session
        if self.unresponsive is not None:
            out["unresponsive"] = self.unresponsive
        return out
