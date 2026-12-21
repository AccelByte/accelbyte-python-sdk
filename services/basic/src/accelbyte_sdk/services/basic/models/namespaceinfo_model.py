# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NamespaceInfo:
    """Namespace details including display name, status, timestamps, and multi-tenant context."""

    client_id: str | None = None
    """ClientId is only present on multi tenant mode with namespace is not publisher namespace"""
    created_at: str | None = None
    """Creation timestamp for the namespace. Format: ISO 8601 (RFC 3339)."""
    display_name: str
    """Namespace display name"""
    is_testing: bool | None = None
    """isTesting flag to indicate whether the namespace is for testing purposes. In multi-tenant mode, only applicable for studio namespaces"""
    namespace: str
    """Namespace identifier."""
    parent_namespace: str | None = None
    """ParentNamespace is only present in multi tenant mode"""
    status: str | None = None
    """Current status of the namespace. Valid values: `ACTIVE`, `INACTIVE`, `DELETED`."""
    updated_at: str | None = None
    """Timestamp when the namespace was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NamespaceInfo":
        return cls(
            client_id=d.get("clientId"),
            created_at=d.get("createdAt"),
            display_name=d.get("displayName"),
            is_testing=d.get("isTesting"),
            namespace=d.get("namespace"),
            parent_namespace=d.get("parentNamespace"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.is_testing is not None:
            out["isTesting"] = self.is_testing
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
