# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .bloomfilterjson_model import BloomFilterJSON
from .oauthcommonuserrevocationlistrecord_model import (
    OauthcommonUserRevocationListRecord,
)


@dataclass(kw_only=True)
class OauthapiRevocationList:
    """List of revoked users and their revocation timestamps."""

    revoked_tokens: BloomFilterJSON
    revoked_users: list[OauthcommonUserRevocationListRecord]
    """List of revoked user records."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthapiRevocationList":
        return cls(
            revoked_tokens=BloomFilterJSON.from_dict(d["revoked_tokens"])
            if d.get("revoked_tokens")
            else None,
            revoked_users=[
                OauthcommonUserRevocationListRecord.from_dict(x)
                for x in d.get("revoked_users") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.revoked_tokens is not None:
            out["revoked_tokens"] = self.revoked_tokens.to_dict()
        if self.revoked_users is not None:
            out["revoked_users"] = [x.to_dict() for x in self.revoked_users]
        return out
