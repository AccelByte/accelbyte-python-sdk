# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GoogleIAPConfigInfo:
    """Google IAP configuration for a namespace, including service account and notification settings."""

    application_name: str | None = None
    """Name of the Google Cloud application used for IAP."""
    namespace: str
    """Game namespace"""
    notification_token_audience: str | None = None
    """Expected audience claim in the notification JWT token. When empty, the system skips audience validation."""
    notification_token_email: str | None = None
    """Expected email claim in the notification JWT token. When empty, the system skips email validation."""
    p12_file_name: str | None = None
    """Filename of the P12 service account key file."""
    package_name: str | None = None
    """Android package name of the application."""
    service_account_id: str | None = None
    """Google Cloud service account ID used for IAP verification."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GoogleIAPConfigInfo":
        return cls(
            application_name=d.get("applicationName"),
            namespace=d.get("namespace"),
            notification_token_audience=d.get("notificationTokenAudience"),
            notification_token_email=d.get("notificationTokenEmail"),
            p12_file_name=d.get("p12FileName"),
            package_name=d.get("packageName"),
            service_account_id=d.get("serviceAccountId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.application_name is not None:
            out["applicationName"] = self.application_name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.notification_token_audience is not None:
            out["notificationTokenAudience"] = self.notification_token_audience
        if self.notification_token_email is not None:
            out["notificationTokenEmail"] = self.notification_token_email
        if self.p12_file_name is not None:
            out["p12FileName"] = self.p12_file_name
        if self.package_name is not None:
            out["packageName"] = self.package_name
        if self.service_account_id is not None:
            out["serviceAccountId"] = self.service_account_id
        return out
