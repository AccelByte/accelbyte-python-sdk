# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiimagelistitem_model import APIImageListItem
from .apipaginginfo_model import APIPagingInfo


@dataclass(kw_only=True)
class APIImageList:
    """Paginated list of images."""

    images: list[APIImageListItem]
    """Images returned for the current page."""
    paging: APIPagingInfo

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIImageList":
        return cls(
            images=[APIImageListItem.from_dict(x) for x in d.get("images") or []],
            paging=APIPagingInfo.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
