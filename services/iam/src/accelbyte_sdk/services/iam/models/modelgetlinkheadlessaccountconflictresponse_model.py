# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelaccountprogressioninfo_model import ModelAccountProgressionInfo


@dataclass(kw_only=True)
class ModelGetLinkHeadlessAccountConflictResponse:
    """Platform link conflict details for a headless account."""

    current_account: ModelAccountProgressionInfo | None = None
    """Linked account details for the current user. Present when there is no platform link conflict and the platform is not already linked."""
    headless_account: ModelAccountProgressionInfo | None = None
    """Headless account details involved in the link attempt. Present when there is no platform link conflict and the platform is not already linked."""
    platform_already_linked: bool
    """If full account already linked to this platform"""
    platform_id: str
    """Third-party platform identifier."""
    platform_link_conflict: bool
    """If linked to this platform's other account"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelGetLinkHeadlessAccountConflictResponse":
        return cls(
            current_account=ModelAccountProgressionInfo.from_dict(d["currentAccount"])
            if d.get("currentAccount")
            else None,
            headless_account=ModelAccountProgressionInfo.from_dict(d["headlessAccount"])
            if d.get("headlessAccount")
            else None,
            platform_already_linked=d.get("platformAlreadyLinked"),
            platform_id=d.get("platformId"),
            platform_link_conflict=d.get("platformLinkConflict"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_account is not None:
            out["currentAccount"] = self.current_account.to_dict()
        if self.headless_account is not None:
            out["headlessAccount"] = self.headless_account.to_dict()
        if self.platform_already_linked is not None:
            out["platformAlreadyLinked"] = self.platform_already_linked
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_link_conflict is not None:
            out["platformLinkConflict"] = self.platform_link_conflict
        return out
