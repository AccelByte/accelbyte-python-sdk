# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsqldatabasecredentialresponse_model import (
    ApimodelSQLDatabaseCredentialResponse,
)


@dataclass(kw_only=True)
class ApimodelSQLDatabaseResponse:
    accept_sql_secure_credential_handling: bool
    """Whether the app accepts secure credential handling for the SQL database."""
    app_id: str
    """Unique identifier for the Extend app."""
    credentials: ApimodelSQLDatabaseCredentialResponse
    db_id: str
    """Unique identifier for the SQL database."""
    db_name: str
    """Name of the SQL database."""
    game_namespace: str
    """Game namespace the database belongs to."""
    hostnames: str
    """Connection hostnames for the database."""
    platform_name: str
    """Cloud platform hosting the database, such as AWS."""
    resource_id: str
    """Unique identifier for the SQL cluster hosting the database."""
    resource_status: str
    """Current provisioning status of the SQL cluster."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSQLDatabaseResponse":
        return cls(
            accept_sql_secure_credential_handling=d.get(
                "acceptSQLSecureCredentialHandling"
            ),
            app_id=d.get("appId"),
            credentials=ApimodelSQLDatabaseCredentialResponse.from_dict(
                d["credentials"]
            )
            if d.get("credentials")
            else None,
            db_id=d.get("dbId"),
            db_name=d.get("dbName"),
            game_namespace=d.get("gameNamespace"),
            hostnames=d.get("hostnames"),
            platform_name=d.get("platformName"),
            resource_id=d.get("resourceId"),
            resource_status=d.get("resourceStatus"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accept_sql_secure_credential_handling is not None:
            out[
                "acceptSQLSecureCredentialHandling"
            ] = self.accept_sql_secure_credential_handling
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.credentials is not None:
            out["credentials"] = self.credentials.to_dict()
        if self.db_id is not None:
            out["dbId"] = self.db_id
        if self.db_name is not None:
            out["dbName"] = self.db_name
        if self.game_namespace is not None:
            out["gameNamespace"] = self.game_namespace
        if self.hostnames is not None:
            out["hostnames"] = self.hostnames
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.resource_id is not None:
            out["resourceId"] = self.resource_id
        if self.resource_status is not None:
            out["resourceStatus"] = self.resource_status
        return out
