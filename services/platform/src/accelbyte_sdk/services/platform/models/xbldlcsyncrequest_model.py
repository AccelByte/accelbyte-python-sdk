# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblDLCSyncRequest:
    """Request to sync Xbox DLC entitlements for a user."""

    xsts_token: str | None = None
    """XSTS token used to authenticate the Xbox user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblDLCSyncRequest":
        return cls(
            xsts_token=d.get("xstsToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.xsts_token is not None:
            out["xstsToken"] = self.xsts_token
        return out
