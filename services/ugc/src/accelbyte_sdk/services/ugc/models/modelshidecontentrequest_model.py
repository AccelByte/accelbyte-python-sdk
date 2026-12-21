# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsHideContentRequest:
    """Details for toggling the visibility of UGC content."""

    is_hidden: bool
    """Whether to hide the content from public listing. Set to true to hide, false to show."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsHideContentRequest":
        return cls(
            is_hidden=d.get("isHidden"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_hidden is not None:
            out["isHidden"] = self.is_hidden
        return out
