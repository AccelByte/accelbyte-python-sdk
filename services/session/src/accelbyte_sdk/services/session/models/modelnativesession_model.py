# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelnativesessionmember_model import ModelNativeSessionMember


@dataclass(kw_only=True)
class ModelNativeSession:
    """Native platform session record for cross-platform session synchronization."""

    created_at: str
    """Timestamp of native session creation. Format: ISO 8601 (RFC 3339)."""
    deleted_at: str
    """Timestamp of native session deletion, or empty if still active. Format: ISO 8601 (RFC 3339)."""
    push_context_id: str
    """Push notification context ID for this native session."""
    id_: str
    """Unique identifier of the native session."""
    members: list[ModelNativeSessionMember]
    """List of members in the native platform session."""
    namespace: str
    """Game namespace the native session belongs to."""
    native_session_platforms: dict[str, str]
    """Map of platform identifiers to their native session data."""
    persistent: bool
    """Whether the native session persists after all members leave. Defaults to false."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNativeSession":
        return cls(
            created_at=d.get("CreatedAt"),
            deleted_at=d.get("DeletedAt"),
            push_context_id=d.get("PushContextID"),
            id_=d.get("id"),
            members=[
                ModelNativeSessionMember.from_dict(x) for x in d.get("members") or []
            ],
            namespace=d.get("namespace"),
            native_session_platforms=d.get("nativeSessionPlatforms"),
            persistent=d.get("persistent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.deleted_at is not None:
            out["DeletedAt"] = self.deleted_at
        if self.push_context_id is not None:
            out["PushContextID"] = self.push_context_id
        if self.id_ is not None:
            out["id"] = self.id_
        if self.members is not None:
            out["members"] = [x.to_dict() for x in self.members]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.native_session_platforms is not None:
            out["nativeSessionPlatforms"] = self.native_session_platforms
        if self.persistent is not None:
            out["persistent"] = self.persistent
        return out
