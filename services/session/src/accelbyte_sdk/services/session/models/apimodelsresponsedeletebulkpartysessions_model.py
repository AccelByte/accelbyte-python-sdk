# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsResponseDeleteBulkPartySessions:
    """Individual result entry from a bulk party session deletion."""

    error: str
    """Error message if the service failed to delete the party session."""
    id_: str
    """Unique identifier of the party session."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsResponseDeleteBulkPartySessions":
        return cls(
            error=d.get("error"),
            id_=d.get("id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error is not None:
            out["error"] = self.error
        if self.id_ is not None:
            out["id"] = self.id_
        return out
