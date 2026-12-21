# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIArtifactURLResponse:
    """Signed URL returned for downloading an artifact."""

    url: str
    """Signed URL clients can use to access the artifact."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIArtifactURLResponse":
        return cls(
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.url is not None:
            out["url"] = self.url
        return out
