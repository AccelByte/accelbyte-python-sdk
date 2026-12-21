# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserDataURL:
    """Download URL for a user's personal data package."""

    url: str
    """Download URL for the user's personal data."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserDataURL":
        return cls(
            url=d.get("URL"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.url is not None:
            out["URL"] = self.url
        return out
