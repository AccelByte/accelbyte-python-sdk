# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelscontentdownloadresponse_model import ModelsContentDownloadResponse
from .modelspagingcursor_model import ModelsPagingCursor


@dataclass(kw_only=True)
class ModelsPaginatedContentDownloadResponse:
    """Paginated list of V2 content download entries."""

    data: list[ModelsContentDownloadResponse]
    """List of V2 content download entries for the current page."""
    paging: ModelsPagingCursor

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPaginatedContentDownloadResponse":
        return cls(
            data=[
                ModelsContentDownloadResponse.from_dict(x) for x in d.get("data") or []
            ],
            paging=ModelsPagingCursor.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
