# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblUserSessionRequest:
    """A DTO object for xbl user session"""

    game_session_id: str
    """Unique identifier for the game session."""
    payload: dict[str, Any]
    """Session objects"""
    scid: str
    """Service config id"""
    session_template_name: str
    """Name of the session template used for the Xbox session."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblUserSessionRequest":
        return cls(
            game_session_id=d.get("gameSessionId"),
            payload=d.get("payload"),
            scid=d.get("scid"),
            session_template_name=d.get("sessionTemplateName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.game_session_id is not None:
            out["gameSessionId"] = self.game_session_id
        if self.payload is not None:
            out["payload"] = self.payload
        if self.scid is not None:
            out["scid"] = self.scid
        if self.session_template_name is not None:
            out["sessionTemplateName"] = self.session_template_name
        return out
