# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelTicketEndpointAction:
    """HATEOAS link describing an action available on a login queue ticket."""

    action: str
    """Name of the action (e.g., cancel, refresh)."""
    href: str
    """URL for invoking the action."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelTicketEndpointAction":
        return cls(
            action=d.get("action"),
            href=d.get("href"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.href is not None:
            out["href"] = self.href
        return out
