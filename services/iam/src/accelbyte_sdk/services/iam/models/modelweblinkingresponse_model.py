# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelWebLinkingResponse:
    """Response containing a web linking URL and state token for third-party platform linking."""

    state: str
    """State token for verifying the linking callback."""
    third_party_url: str
    """URL to redirect the user to for linking the third-party platform account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelWebLinkingResponse":
        return cls(
            state=d.get("state"),
            third_party_url=d.get("third_party_url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.state is not None:
            out["state"] = self.state
        if self.third_party_url is not None:
            out["third_party_url"] = self.third_party_url
        return out
