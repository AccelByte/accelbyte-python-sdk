# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelspublicconfiguration_model import ApimodelsPublicConfiguration
from .apimodelsuserresponse_model import ApimodelsUserResponse


@dataclass(kw_only=True)
class ApimodelsPartySessionResponse:
    """Party session details including members, storage, and join information."""

    attributes: dict[str, Any] | None = None
    """Custom key-value attributes for the party session."""
    code: str
    """Join code that players can use to join this party directly."""
    configuration: ApimodelsPublicConfiguration
    created_at: str
    """Timestamp of party creation. Format: ISO 8601 (RFC 3339)."""
    created_by: str
    """AccelByte user ID of the player who created the party."""
    expired_at: str | None = None
    """Timestamp when the party session expires. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier of the party session."""
    is_active: bool
    """Whether the party currently has at least one active member. Defaults to false."""
    is_full: bool
    """Whether the party has reached its member capacity cap. Defaults to false."""
    leader_id: str
    """AccelByte user ID of the current party leader."""
    members: list[ApimodelsUserResponse]
    """List of current party members and their statuses."""
    namespace: str
    """Game namespace the party belongs to."""
    storage: dict[str, Any] | None = None
    """Party storage data organized by member user ID."""
    updated_at: str
    """Timestamp when the party was last updated. Format: ISO 8601 (RFC 3339)."""
    version: int
    """Current version of the party, used for optimistic concurrency control."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPartySessionResponse":
        return cls(
            attributes=d.get("attributes"),
            code=d.get("code"),
            configuration=ApimodelsPublicConfiguration.from_dict(d["configuration"])
            if d.get("configuration")
            else None,
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            expired_at=d.get("expiredAt"),
            id_=d.get("id"),
            is_active=d.get("isActive"),
            is_full=d.get("isFull"),
            leader_id=d.get("leaderID"),
            members=[
                ApimodelsUserResponse.from_dict(x) for x in d.get("members") or []
            ],
            namespace=d.get("namespace"),
            storage=d.get("storage"),
            updated_at=d.get("updatedAt"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.code is not None:
            out["code"] = self.code
        if self.configuration is not None:
            out["configuration"] = self.configuration.to_dict()
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.is_full is not None:
            out["isFull"] = self.is_full
        if self.leader_id is not None:
            out["leaderID"] = self.leader_id
        if self.members is not None:
            out["members"] = [x.to_dict() for x in self.members]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.storage is not None:
            out["storage"] = self.storage
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.version is not None:
            out["version"] = self.version
        return out
