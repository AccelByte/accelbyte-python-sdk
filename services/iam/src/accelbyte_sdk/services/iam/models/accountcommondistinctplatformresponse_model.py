# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommondistinctlinkedplatform_model import (
    AccountcommonDistinctLinkedPlatform,
)


@dataclass(kw_only=True)
class AccountcommonDistinctPlatformResponse:
    """List of distinct linked platform entries for a user."""

    platforms: list[AccountcommonDistinctLinkedPlatform]
    """List of distinct platform entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonDistinctPlatformResponse":
        return cls(
            platforms=[
                AccountcommonDistinctLinkedPlatform.from_dict(x)
                for x in d.get("platforms") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platforms is not None:
            out["platforms"] = [x.to_dict() for x in self.platforms]
        return out
