# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelDeleteNoSQLResourceResponse:
    """Response returned after deleting a NoSQL resource."""

    platform_name: str
    """Name of the cloud platform hosting the resource."""
    resource_id: str
    """Unique identifier of the deleted resource."""
    resource_name: str
    """Name of the deleted resource."""
    resource_type: str
    """Type of the deleted resource."""
    studio_name: str
    """Studio namespace the resource belonged to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelDeleteNoSQLResourceResponse":
        return cls(
            platform_name=d.get("platformName"),
            resource_id=d.get("resourceId"),
            resource_name=d.get("resourceName"),
            resource_type=d.get("resourceType"),
            studio_name=d.get("studioName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.resource_id is not None:
            out["resourceId"] = self.resource_id
        if self.resource_name is not None:
            out["resourceName"] = self.resource_name
        if self.resource_type is not None:
            out["resourceType"] = self.resource_type
        if self.studio_name is not None:
            out["studioName"] = self.studio_name
        return out
