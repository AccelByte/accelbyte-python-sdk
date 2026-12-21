# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCreateSQLDatabaseCredentialRequest:
    password: str
    """Password for the new credential."""
    username: str
    """Username for the new credential."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelCreateSQLDatabaseCredentialRequest":
        return cls(
            password=d.get("password"),
            username=d.get("username"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.password is not None:
            out["password"] = self.password
        if self.username is not None:
            out["username"] = self.username
        return out
