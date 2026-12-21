# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class WxPayConfigInfo:
    """A DTO object for wxpay config."""

    app_id: str | None = None
    """Wxpay appId"""
    cert_path: str | None = None
    """Wxpay cert file name"""
    key: str | None = None
    """Wxpay key"""
    mchid: str | None = None
    """Wxpay mchid"""
    return_url: str | None = None
    """Return URL after payment completion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "WxPayConfigInfo":
        return cls(
            app_id=d.get("appId"),
            cert_path=d.get("certPath"),
            key=d.get("key"),
            mchid=d.get("mchid"),
            return_url=d.get("returnUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.cert_path is not None:
            out["certPath"] = self.cert_path
        if self.key is not None:
            out["key"] = self.key
        if self.mchid is not None:
            out["mchid"] = self.mchid
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        return out
