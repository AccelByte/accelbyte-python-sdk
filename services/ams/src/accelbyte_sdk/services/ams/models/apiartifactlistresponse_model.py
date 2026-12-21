# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiartifactresponse_model import APIArtifactResponse


@dataclass(kw_only=True)
class APIArtifactListResponse:
    """List of artifacts returned by the artifact query."""

    data: list[APIArtifactResponse]
    """Artifacts that match the requested filters."""
    total_data: int
    """Total number of matching artifacts."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIArtifactListResponse":
        return cls(
            data=[APIArtifactResponse.from_dict(x) for x in d.get("data") or []],
            total_data=d.get("totalData"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.total_data is not None:
            out["totalData"] = self.total_data
        return out
