# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelpubliciamclientresponse_model import ApimodelPublicIAMClientResponse


@dataclass(kw_only=True)
class ApimodelAppUIResponse:
    app_ui_id: str
    """Unique identifier for the App UI instance."""
    asset_base_path: str
    """Base path under which the App UI assets are served."""
    created_at: str
    """Timestamp when the App UI instance was created. Format: ISO 8601 (RFC 3339)."""
    current_file_version: str
    """Version label of the currently served App UI assets."""
    game_namespace: str
    """Game namespace the App UI instance belongs to."""
    name: str
    """Name of the App UI instance."""
    public_iam_client: ApimodelPublicIAMClientResponse | None = None
    updated_at: str
    """Timestamp when the App UI instance was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelAppUIResponse":
        return cls(
            app_ui_id=d.get("appUiId"),
            asset_base_path=d.get("assetBasePath"),
            created_at=d.get("createdAt"),
            current_file_version=d.get("currentFileVersion"),
            game_namespace=d.get("gameNamespace"),
            name=d.get("name"),
            public_iam_client=ApimodelPublicIAMClientResponse.from_dict(
                d["publicIamClient"]
            )
            if d.get("publicIamClient")
            else None,
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_ui_id is not None:
            out["appUiId"] = self.app_ui_id
        if self.asset_base_path is not None:
            out["assetBasePath"] = self.asset_base_path
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.current_file_version is not None:
            out["currentFileVersion"] = self.current_file_version
        if self.game_namespace is not None:
            out["gameNamespace"] = self.game_namespace
        if self.name is not None:
            out["name"] = self.name
        if self.public_iam_client is not None:
            out["publicIamClient"] = self.public_iam_client.to_dict()
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
