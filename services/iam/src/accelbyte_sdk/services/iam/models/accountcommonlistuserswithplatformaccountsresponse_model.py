# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonuserwithplatformaccounts_model import (
    AccountcommonUserWithPlatformAccounts,
)
from .accountcommonpagination_model import AccountcommonPagination


@dataclass(kw_only=True)
class AccountcommonListUsersWithPlatformAccountsResponse:
    """Paginated list of users with linked platform accounts."""

    data: list[AccountcommonUserWithPlatformAccounts]
    """List of user entries with platform account details."""
    paging: AccountcommonPagination
    total_data: int
    """Total number of users matching the query."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "AccountcommonListUsersWithPlatformAccountsResponse":
        return cls(
            data=[
                AccountcommonUserWithPlatformAccounts.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=AccountcommonPagination.from_dict(d["paging"])
            if d.get("paging")
            else None,
            total_data=d.get("totalData"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        if self.total_data is not None:
            out["totalData"] = self.total_data
        return out
