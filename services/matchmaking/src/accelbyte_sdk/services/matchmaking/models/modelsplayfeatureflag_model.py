# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPlayFeatureFlag:
    """Feature flags controlling automatic match cancellation behavior for a namespace."""

    enable_auto_cancel_match_user_disconnect: bool
    """Whether to automatically cancel a match when a player disconnects."""
    enable_auto_cancel_match_user_leave: bool
    """Whether to automatically cancel a match when a player leaves the session."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPlayFeatureFlag":
        return cls(
            enable_auto_cancel_match_user_disconnect=d.get(
                "ENABLE_AUTO_CANCEL_MATCH_USER_DISCONNECT"
            ),
            enable_auto_cancel_match_user_leave=d.get(
                "ENABLE_AUTO_CANCEL_MATCH_USER_LEAVE"
            ),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_auto_cancel_match_user_disconnect is not None:
            out[
                "ENABLE_AUTO_CANCEL_MATCH_USER_DISCONNECT"
            ] = self.enable_auto_cancel_match_user_disconnect
        if self.enable_auto_cancel_match_user_leave is not None:
            out[
                "ENABLE_AUTO_CANCEL_MATCH_USER_LEAVE"
            ] = self.enable_auto_cancel_match_user_leave
        return out
