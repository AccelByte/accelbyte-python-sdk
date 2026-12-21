# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelnosqldatabasecredentialresponse_model import (
    ApimodelNoSQLDatabaseCredentialResponse,
)


@dataclass(kw_only=True)
class ApimodelNoSQLDatabaseResponse:
    """NoSQL database details for an extend app."""

    accept_nosql_secure_credential_handling: bool
    app_id: str
    """Unique identifier of the extend app."""
    credentials: ApimodelNoSQLDatabaseCredentialResponse
    db_id: str
    """Unique identifier of the database."""
    db_name: str
    """Name of the database."""
    game_namespace: str
    """Game namespace the database belongs to."""
    hostnames: str
    """List of hostnames for connecting to the database."""
    platform_name: str
    """Name of the cloud platform hosting the database."""
    resource_id: str
    """Unique identifier of the NoSQL cluster resource."""
    resource_status: str
    """Current state of the NoSQL cluster. Valid values: `available`, `creating`, `updating`, `starting`, `stopping`, `stopped`, `deleting`, `maintenance`, `failed`, `unknown`."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelNoSQLDatabaseResponse":
        return cls(
            accept_nosql_secure_credential_handling=d.get(
                "acceptNosqlSecureCredentialHandling"
            ),
            app_id=d.get("appId"),
            credentials=ApimodelNoSQLDatabaseCredentialResponse.from_dict(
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
        if self.accept_nosql_secure_credential_handling is not None:
            out[
                "acceptNosqlSecureCredentialHandling"
            ] = self.accept_nosql_secure_credential_handling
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
