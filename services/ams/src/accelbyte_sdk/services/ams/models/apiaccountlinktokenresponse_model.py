# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIAccountLinkTokenResponse:
    """Link token returned for associating an AMS account with a namespace."""

    token: str
    """Link token used to associate the account with the namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIAccountLinkTokenResponse":
        return cls(
            token=d.get("token"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.token is not None:
            out["token"] = self.token
        return out
