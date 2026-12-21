# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsS2SUserDataURL:
    """Download URL for a user's personal data package, available once the retrieval request completes."""

    url: str
    """Download URL for the user's personal data, available when the request has completed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsS2SUserDataURL":
        return cls(
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.url is not None:
            out["url"] = self.url
        return out
