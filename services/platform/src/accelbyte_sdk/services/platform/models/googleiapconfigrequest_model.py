# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GoogleIAPConfigRequest:
    """Request to configure Google IAP integration with service account and notification settings."""

    application_name: str
    """Name of the Google Cloud application used for IAP."""
    notification_token_audience: str | None = None
    """Expected audience claim in the notification JWT token. When empty, the system skips audience validation."""
    notification_token_email: str | None = None
    """Expected email claim in the notification JWT token. When empty, the system skips email validation."""
    package_name: str
    """Android package name of the application."""
    service_account_id: str
    """Google Cloud service account ID used for IAP verification."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GoogleIAPConfigRequest":
        return cls(
            application_name=d.get("applicationName"),
            notification_token_audience=d.get("notificationTokenAudience"),
            notification_token_email=d.get("notificationTokenEmail"),
            package_name=d.get("packageName"),
            service_account_id=d.get("serviceAccountId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.application_name is not None:
            out["applicationName"] = self.application_name
        if self.notification_token_audience is not None:
            out["notificationTokenAudience"] = self.notification_token_audience
        if self.notification_token_email is not None:
            out["notificationTokenEmail"] = self.notification_token_email
        if self.package_name is not None:
            out["packageName"] = self.package_name
        if self.service_account_id is not None:
            out["serviceAccountId"] = self.service_account_id
        return out
