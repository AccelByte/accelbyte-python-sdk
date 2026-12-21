# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlayStationIAPConfigInfo:
    """PlayStation IAP configuration for a namespace."""

    back_office_server_client_id: str | None = None
    """Back office server clientId"""
    back_office_server_client_secret: str | None = None
    """Client secret for the PlayStation back-office server."""
    enable_stream_job: bool | None = None
    """Enable PSN stream event job, will enable stream event job to sync PSN refund charge back etc event if it's true"""
    environment: str | None = None
    """PlayStation environment (sandbox or production)."""
    namespace: str
    """Game namespace."""
    stream_name: str | None = None
    """PlayStation event stream name for IAP notifications."""
    stream_partner_name: str | None = None
    """PlayStation event stream partner name."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlayStationIAPConfigInfo":
        return cls(
            back_office_server_client_id=d.get("backOfficeServerClientId"),
            back_office_server_client_secret=d.get("backOfficeServerClientSecret"),
            enable_stream_job=d.get("enableStreamJob"),
            environment=d.get("environment"),
            namespace=d.get("namespace"),
            stream_name=d.get("streamName"),
            stream_partner_name=d.get("streamPartnerName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.back_office_server_client_id is not None:
            out["backOfficeServerClientId"] = self.back_office_server_client_id
        if self.back_office_server_client_secret is not None:
            out["backOfficeServerClientSecret"] = self.back_office_server_client_secret
        if self.enable_stream_job is not None:
            out["enableStreamJob"] = self.enable_stream_job
        if self.environment is not None:
            out["environment"] = self.environment
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.stream_name is not None:
            out["streamName"] = self.stream_name
        if self.stream_partner_name is not None:
            out["streamPartnerName"] = self.stream_partner_name
        return out
