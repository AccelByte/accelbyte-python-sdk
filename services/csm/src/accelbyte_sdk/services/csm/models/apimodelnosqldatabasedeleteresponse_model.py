# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelNoSQLDatabaseDeleteResponse:
    """Response returned after deleting a NoSQL database."""

    db_id: str
    """Unique identifier of the deleted database."""
    db_name: str
    """Name of the deleted database."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelNoSQLDatabaseDeleteResponse":
        return cls(
            db_id=d.get("dbId"),
            db_name=d.get("dbName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.db_id is not None:
            out["dbId"] = self.db_id
        if self.db_name is not None:
            out["dbName"] = self.db_name
        return out
