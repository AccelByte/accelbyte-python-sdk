# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelOneTimeLinkingCodeResponse:
    """One-time linking code and URL for initiating a third-party platform account link."""

    exp: int
    """Number of seconds until the code expires."""
    one_time_link_code: str
    """One-time code used to complete the platform account linking."""
    one_time_link_url: str
    """URL to redirect the user to for completing the platform account linking."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelOneTimeLinkingCodeResponse":
        return cls(
            exp=d.get("exp"),
            one_time_link_code=d.get("oneTimeLinkCode"),
            one_time_link_url=d.get("oneTimeLinkUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.exp is not None:
            out["exp"] = self.exp
        if self.one_time_link_code is not None:
            out["oneTimeLinkCode"] = self.one_time_link_code
        if self.one_time_link_url is not None:
            out["oneTimeLinkUrl"] = self.one_time_link_url
        return out
