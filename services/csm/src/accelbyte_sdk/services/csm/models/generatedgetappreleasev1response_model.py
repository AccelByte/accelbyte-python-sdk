# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GeneratedGetAppReleaseV1Response:
    """Details of an app's current release."""

    deployment_id: str | None = None
    """Unique identifier of the deployment associated with this release."""
    image_tag: str | None = None
    """Container image tag for this release."""
    release_date: str | None = None
    """Timestamp when this release was created. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GeneratedGetAppReleaseV1Response":
        return cls(
            deployment_id=d.get("deploymentId"),
            image_tag=d.get("imageTag"),
            release_date=d.get("releaseDate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deployment_id is not None:
            out["deploymentId"] = self.deployment_id
        if self.image_tag is not None:
            out["imageTag"] = self.image_tag
        if self.release_date is not None:
            out["releaseDate"] = self.release_date
        return out
