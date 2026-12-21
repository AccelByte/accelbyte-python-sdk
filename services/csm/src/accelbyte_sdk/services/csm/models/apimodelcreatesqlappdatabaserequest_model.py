# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsqldatabaseacknowledgements_model import (
    ApimodelSQLDatabaseAcknowledgements,
)


@dataclass(kw_only=True)
class ApimodelCreateSQLAppDatabaseRequest:
    acknowledgements: ApimodelSQLDatabaseAcknowledgements
    db_name: str
    """Name for the new SQL database."""
    password: str
    """Password for the database credential."""
    username: str
    """Username for the database credential."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCreateSQLAppDatabaseRequest":
        return cls(
            acknowledgements=ApimodelSQLDatabaseAcknowledgements.from_dict(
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
