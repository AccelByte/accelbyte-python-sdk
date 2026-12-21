# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIImageListItem:
    """Summary metadata for an image in list responses."""

    created_at: str
    delete_at: str | None = None
    """Time when the system will delete the image."""
    executable: str
    """Executable file or entrypoint used by the image."""
    id_: str
    """Unique identifier for the image."""
    is_protected: bool
    """Whether the system protects the image from deletion."""
    name: str
    """Name of the image."""
    referencing_configs: int
    """Number of development server configurations that reference the image."""
    referencing_fleets: int
    """Number of fleets that reference the image."""
    size_in_byte: int
    """Size of the image in bytes."""
    status: str
    """Current lifecycle status of the image."""
    tags: list[str]
    """Tags associated with the image."""
    target_architecture: str
    """Target architecture supported by the image."""
    uploaded_at: str
    uploaded_by: str
    """Identity of the user or system that uploaded the image."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIImageListItem":
        return cls(
            created_at=d.get("createdAt"),
            delete_at=d.get("deleteAt"),
            executable=d.get("executable"),
            id_=d.get("id"),
            is_protected=d.get("isProtected"),
            name=d.get("name"),
            referencing_configs=d.get("referencingConfigs"),
            referencing_fleets=d.get("referencingFleets"),
            size_in_byte=d.get("sizeInByte"),
            status=d.get("status"),
            tags=d.get("tags", []),
            target_architecture=d.get("targetArchitecture"),
            uploaded_at=d.get("uploadedAt"),
            uploaded_by=d.get("uploadedBy"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.delete_at is not None:
            out["deleteAt"] = self.delete_at
        if self.executable is not None:
            out["executable"] = self.executable
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_protected is not None:
            out["isProtected"] = self.is_protected
        if self.name is not None:
            out["name"] = self.name
        if self.referencing_configs is not None:
            out["referencingConfigs"] = self.referencing_configs
        if self.referencing_fleets is not None:
            out["referencingFleets"] = self.referencing_fleets
        if self.size_in_byte is not None:
            out["sizeInByte"] = self.size_in_byte
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
        if self.target_architecture is not None:
            out["targetArchitecture"] = self.target_architecture
        if self.uploaded_at is not None:
            out["uploadedAt"] = self.uploaded_at
        if self.uploaded_by is not None:
            out["uploadedBy"] = self.uploaded_by
        return out
