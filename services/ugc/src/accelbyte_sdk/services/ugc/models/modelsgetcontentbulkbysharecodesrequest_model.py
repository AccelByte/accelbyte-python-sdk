# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetContentBulkByShareCodesRequest:
    """Details for bulk-fetching content by share codes."""

    share_codes: list[str]
    """List of share codes identifying the content items to retrieve."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetContentBulkByShareCodesRequest":
        return cls(
            share_codes=d.get("shareCodes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.share_codes is not None:
            out["shareCodes"] = self.share_codes
        return out
