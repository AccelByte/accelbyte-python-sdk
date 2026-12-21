# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRetentionSettingsResponse:
    cleanup_mode: str
    """Effective cleanup mode. Valid values: off, report, delete."""
    first_delete_at: str | None = None
    """When the cleanup job first deleted rows in the namespace. Absent until then."""
    namespace: str
    """Game namespace."""
    read_filter: bool
    """Whether rows past their retention date are hidden from reads."""
    source: str
    """default when the namespace has no stored settings (the service default applies), stored when settings were saved."""
    updated_at: str | None = None
    """When the stored settings were last changed. Absent for default settings."""
    updated_by: str | None = None
    """User ID that last changed the stored settings. Absent for default settings."""
    warning: str | None = None
    """Set when the request was applied with a caveat, for example readFilter kept on because rows were already deleted."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRetentionSettingsResponse":
        return cls(
            cleanup_mode=d.get("cleanupMode"),
            first_delete_at=d.get("firstDeleteAt"),
            namespace=d.get("namespace"),
            read_filter=d.get("readFilter"),
            source=d.get("source"),
            updated_at=d.get("updatedAt"),
            updated_by=d.get("updatedBy"),
            warning=d.get("warning"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cleanup_mode is not None:
            out["cleanupMode"] = self.cleanup_mode
        if self.first_delete_at is not None:
            out["firstDeleteAt"] = self.first_delete_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.read_filter is not None:
            out["readFilter"] = self.read_filter
        if self.source is not None:
            out["source"] = self.source
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.updated_by is not None:
            out["updatedBy"] = self.updated_by
        if self.warning is not None:
            out["warning"] = self.warning
        return out
