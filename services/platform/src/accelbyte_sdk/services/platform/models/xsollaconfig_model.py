# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XsollaConfig:
    """A DTO object for updating xsolla config."""

    api_key: str | None = None
    """Api key, max length is 4096"""
    flow_completion_url: str | None = None
    """Flow completion url, max length is 2000"""
    merchant_id: int | None = None
    """Merchant identifier in the Xsolla system."""
    project_id: int | None = None
    """Project identifier in the Xsolla system."""
    project_secret_key: str | None = None
    """Project secret key, max length is 4096"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XsollaConfig":
        return cls(
            api_key=d.get("apiKey"),
            flow_completion_url=d.get("flowCompletionUrl"),
            merchant_id=d.get("merchantId"),
            project_id=d.get("projectId"),
            project_secret_key=d.get("projectSecretKey"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.api_key is not None:
            out["apiKey"] = self.api_key
        if self.flow_completion_url is not None:
            out["flowCompletionUrl"] = self.flow_completion_url
        if self.merchant_id is not None:
            out["merchantId"] = self.merchant_id
        if self.project_id is not None:
            out["projectId"] = self.project_id
        if self.project_secret_key is not None:
            out["projectSecretKey"] = self.project_secret_key
        return out
