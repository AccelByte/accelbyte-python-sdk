# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonstudiodomainssoresponse_model import (
    AccountcommonStudioDomainSSOResponse,
)


@dataclass(kw_only=True)
class AccountcommonStudioDomainResponse:
    code: str | None = None
    """Verification code. Only set while the domain is pending and the code has not expired."""
    created_at: str
    """Time the domain was added."""
    domain: str
    """Domain in lower-case ASCII (punycode) form."""
    expires_at: str | None = None
    """Time the verification code expires."""
    last_check_at: str | None = None
    """Time of the last DNS check."""
    last_check_result: str | None = None
    """Result of the last DNS check."""
    message: str | None = None
    """Result of the verification attempt."""
    sso_domains: list[AccountcommonStudioDomainSSOResponse]
    """SSO settings of the domain."""
    status: str
    """Verification status of the domain."""
    studio_namespace: str | None = None
    """Namespace of the studio that claims the domain. Only set in the list of all studios."""
    txt_record_name: str | None = None
    """Name of the DNS TXT record to add. Only set while the domain is pending and the code has not expired."""
    txt_record_value: str | None = None
    """Value of the DNS TXT record to add. Only set while the domain is pending and the code has not expired."""
    updated_at: str
    """Time the domain was last updated."""
    verified_at: str | None = None
    """Time the domain was verified."""
    verified_by: str | None = None
    """User ID that verified the domain, or system when the periodic check verified it."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonStudioDomainResponse":
        return cls(
            code=d.get("code"),
            created_at=d.get("createdAt"),
            domain=d.get("domain"),
            expires_at=d.get("expiresAt"),
            last_check_at=d.get("lastCheckAt"),
            last_check_result=d.get("lastCheckResult"),
            message=d.get("message"),
            sso_domains=[
                AccountcommonStudioDomainSSOResponse.from_dict(x)
                for x in d.get("ssoDomains") or []
            ],
            status=d.get("status"),
            studio_namespace=d.get("studioNamespace"),
            txt_record_name=d.get("txtRecordName"),
            txt_record_value=d.get("txtRecordValue"),
            updated_at=d.get("updatedAt"),
            verified_at=d.get("verifiedAt"),
            verified_by=d.get("verifiedBy"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.domain is not None:
            out["domain"] = self.domain
        if self.expires_at is not None:
            out["expiresAt"] = self.expires_at
        if self.last_check_at is not None:
            out["lastCheckAt"] = self.last_check_at
        if self.last_check_result is not None:
            out["lastCheckResult"] = self.last_check_result
        if self.message is not None:
            out["message"] = self.message
        if self.sso_domains is not None:
            out["ssoDomains"] = [x.to_dict() for x in self.sso_domains]
        if self.status is not None:
            out["status"] = self.status
        if self.studio_namespace is not None:
            out["studioNamespace"] = self.studio_namespace
        if self.txt_record_name is not None:
            out["txtRecordName"] = self.txt_record_name
        if self.txt_record_value is not None:
            out["txtRecordValue"] = self.txt_record_value
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.verified_at is not None:
            out["verifiedAt"] = self.verified_at
        if self.verified_by is not None:
            out["verifiedBy"] = self.verified_by
        return out
