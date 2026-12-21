# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIArtifactResponse:
    """Artifact details returned by the artifact APIs."""

    artifact_type: str
    """Artifact type collected for the dedicated server."""
    created_on: str
    ds_id: str
    """Unique identifier for the dedicated server associated with the artifact."""
    expires_on: str
    filename: str
    """Filename of the stored artifact."""
    fleet_id: str
    """Unique identifier for the fleet associated with the artifact."""
    id_: str
    """Unique identifier for the artifact."""
    image_id: str
    """Unique identifier for the image associated with the artifact."""
    namespace: str
    """Namespace that owns the artifact."""
    reason: str | None = None
    """Reason the system collected or generated the artifact."""
    region: str
    """Region where the system collected the artifact."""
    size_bytes: int
    """Artifact size in bytes."""
    status: str
    """Current status of the artifact."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIArtifactResponse":
        return cls(
            artifact_type=d.get("artifactType"),
            created_on=d.get("createdOn"),
            ds_id=d.get("dsId"),
            expires_on=d.get("expiresOn"),
            filename=d.get("filename"),
            fleet_id=d.get("fleetId"),
            id_=d.get("id"),
            image_id=d.get("imageId"),
            namespace=d.get("namespace"),
            reason=d.get("reason"),
            region=d.get("region"),
            size_bytes=d.get("sizeBytes"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.artifact_type is not None:
            out["artifactType"] = self.artifact_type
        if self.created_on is not None:
            out["createdOn"] = self.created_on
        if self.ds_id is not None:
            out["dsId"] = self.ds_id
        if self.expires_on is not None:
            out["expiresOn"] = self.expires_on
        if self.filename is not None:
            out["filename"] = self.filename
        if self.fleet_id is not None:
            out["fleetId"] = self.fleet_id
        if self.id_ is not None:
            out["id"] = self.id_
        if self.image_id is not None:
            out["imageId"] = self.image_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.reason is not None:
            out["reason"] = self.reason
        if self.region is not None:
            out["region"] = self.region
        if self.size_bytes is not None:
            out["sizeBytes"] = self.size_bytes
        if self.status is not None:
            out["status"] = self.status
        return out
