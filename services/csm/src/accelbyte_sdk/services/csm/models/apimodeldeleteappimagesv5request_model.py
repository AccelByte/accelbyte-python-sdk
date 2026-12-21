# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelDeleteAppImagesV5Request:
    image_tags: list[str]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelDeleteAppImagesV5Request":
        return cls(
            image_tags=d.get("imageTags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.image_tags is not None:
            out["imageTags"] = self.image_tags
        return out
