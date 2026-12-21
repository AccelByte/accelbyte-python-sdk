# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainendpoint_model import DomainEndpoint
from .domainfinding_model import DomainFinding


@dataclass(kw_only=True)
class DomainEngagement:
    created_at: str | None = None
    endpoints: list[DomainEndpoint] | None = None
    engagement_id: int
    errors: list[str] | None = None
    findings: list[DomainFinding] | None = None
    original_status: str
    status: str
    target_app: str
    target_app_version: str
    target_namespace: str
    test_case_count: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainEngagement":
        return cls(
            created_at=d.get("createdAt"),
            endpoints=[DomainEndpoint.from_dict(x) for x in d.get("endpoints") or []],
            engagement_id=d.get("engagementId"),
            errors=d.get("errors", []),
            findings=[DomainFinding.from_dict(x) for x in d.get("findings") or []],
            original_status=d.get("originalStatus"),
            status=d.get("status"),
            target_app=d.get("targetApp"),
            target_app_version=d.get("targetAppVersion"),
            target_namespace=d.get("targetNamespace"),
            test_case_count=d.get("testCaseCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.endpoints is not None:
            out["endpoints"] = [x.to_dict() for x in self.endpoints]
        if self.engagement_id is not None:
            out["engagementId"] = self.engagement_id
        if self.errors is not None:
            out["errors"] = self.errors
        if self.findings is not None:
            out["findings"] = [x.to_dict() for x in self.findings]
        if self.original_status is not None:
            out["originalStatus"] = self.original_status
        if self.status is not None:
            out["status"] = self.status
        if self.target_app is not None:
            out["targetApp"] = self.target_app
        if self.target_app_version is not None:
            out["targetAppVersion"] = self.target_app_version
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        if self.test_case_count is not None:
            out["testCaseCount"] = self.test_case_count
        return out
