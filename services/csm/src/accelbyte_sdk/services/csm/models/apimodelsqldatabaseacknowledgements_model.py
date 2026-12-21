# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelSQLDatabaseAcknowledgements:
    accept_sql_secure_credential_handling: bool
    """Whether the app accepts secure credential handling for the SQL database."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSQLDatabaseAcknowledgements":
        return cls(
            accept_sql_secure_credential_handling=d.get(
                "acceptSQLSecureCredentialHandling"
            ),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accept_sql_secure_credential_handling is not None:
            out[
                "acceptSQLSecureCredentialHandling"
            ] = self.accept_sql_secure_credential_handling
        return out
