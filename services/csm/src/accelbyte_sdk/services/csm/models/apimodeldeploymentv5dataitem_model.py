# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelDeploymentV5DataItem:
    deleted_at: str | None = None
    deployment_id: str
    image_tag: str
    message: str | None = None
    status: str
    updated_at: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelDeploymentV5DataItem":
        return cls(
            deleted_at=d.get("deletedAt"),
            deployment_id=d.get("deploymentId"),
            image_tag=d.get("imageTag"),
            message=d.get("message"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deleted_at is not None:
            out["deletedAt"] = self.deleted_at
        if self.deployment_id is not None:
            out["deploymentId"] = self.deployment_id
        if self.image_tag is not None:
            out["imageTag"] = self.image_tag
        if self.message is not None:
            out["message"] = self.message
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
