# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformInviteUserRequest:
    additional_data: str | None = None
    """Optional extra data attached to the invitation, as a JSON object string."""
    display_name: str | None = None
    """Display name of the user. When empty, the name of the platform account is used."""
    linking_token: str
    """Linking token returned when the platform account is not linked to any account."""
    namespace: str
    """Namespace to invite the user into."""
    namespace_display_name: str
    """Human-readable name of the namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformInviteUserRequest":
        return cls(
            additional_data=d.get("additionalData"),
            display_name=d.get("displayName"),
            linking_token=d.get("linkingToken"),
            namespace=d.get("namespace"),
            namespace_display_name=d.get("namespaceDisplayName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.linking_token is not None:
            out["linkingToken"] = self.linking_token
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.namespace_display_name is not None:
            out["namespaceDisplayName"] = self.namespace_display_name
        return out
