# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonconflicteduserplatformaccounts_model import (
    AccountcommonConflictedUserPlatformAccounts,
)
from .accountcommonplatformlinkinghistory_model import (
    AccountcommonPlatformLinkingHistory,
)


@dataclass(kw_only=True)
class RestErrorResponseWithConflictedUserPlatformAccounts:
    """Error response for conflicts caused by a prior platform account link conflict."""

    error_code: int
    """AccelByte numeric error code identifying the error type."""
    error_message: str
    """Human-readable description of the error."""
    message_variables: AccountcommonConflictedUserPlatformAccounts | None = None
    previous_linked_platform_account: AccountcommonPlatformLinkingHistory | None = None
    """Previously linked platform account. Present when error code 10200 occurs and the user attempted to link a different account on the same platform."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "RestErrorResponseWithConflictedUserPlatformAccounts":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            message_variables=AccountcommonConflictedUserPlatformAccounts.from_dict(
                d["messageVariables"]
            )
            if d.get("messageVariables")
            else None,
            previous_linked_platform_account=AccountcommonPlatformLinkingHistory.from_dict(
                d["previousLinkedPlatformAccount"]
            )
            if d.get("previousLinkedPlatformAccount")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables.to_dict()
        if self.previous_linked_platform_account is not None:
            out[
                "previousLinkedPlatformAccount"
            ] = self.previous_linked_platform_account.to_dict()
        return out
