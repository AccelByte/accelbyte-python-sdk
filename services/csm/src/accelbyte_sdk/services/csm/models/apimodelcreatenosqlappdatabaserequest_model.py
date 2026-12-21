# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelnosqldatabaseacknowledgements_model import (
    ApimodelNoSQLDatabaseAcknowledgements,
)


@dataclass(kw_only=True)
class ApimodelCreateNoSQLAppDatabaseRequest:
    """Request to create a NoSQL database for an extend app."""

    acknowledgements: ApimodelNoSQLDatabaseAcknowledgements
    db_name: str
    """Name for the new database."""
    password: str
    """Password for the database user."""
    username: str
    """Username for the database user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCreateNoSQLAppDatabaseRequest":
        return cls(
            acknowledgements=ApimodelNoSQLDatabaseAcknowledgements.from_dict(
                d["acknowledgements"]
            )
            if d.get("acknowledgements")
            else None,
            db_name=d.get("dbName"),
            password=d.get("password"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acknowledgements is not None:
            out["acknowledgements"] = self.acknowledgements.to_dict()
        if self.db_name is not None:
            out["dbName"] = self.db_name
        if self.password is not None:
            out["password"] = self.password
        if self.username is not None:
            out["username"] = self.username
        return out
