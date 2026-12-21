# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ReadyRequest:
    dsid: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ReadyRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            dsid=d.get("dsid"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.dsid is not None:
            out["dsid"] = self.dsid
        return out


@dataclass(kw_only=True)
class HeartbeatRequest:
    pass

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "HeartbeatRequest":
        return cls()

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        return out


@dataclass(kw_only=True)
class ClaimRequest:
    session_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ClaimRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            session_id=d.get("sessionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        return out


@dataclass(kw_only=True)
class ResetSessionTimeoutRequest:
    new_timeout: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ResetSessionTimeoutRequest":
        d = d if isinstance(d, dict) else {}
        return cls(
            new_timeout=d.get("new_timeout"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.new_timeout is not None:
            out["new_timeout"] = self.new_timeout
        return out


@dataclass(kw_only=True)
class DrainNotif:
    current_state: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DrainNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            current_state=d.get("currentState"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_state is not None:
            out["currentState"] = self.current_state
        return out


__all__ = [
    "ReadyRequest",
    "HeartbeatRequest",
    "ClaimRequest",
    "ResetSessionTimeoutRequest",
    "DrainNotif",
]
