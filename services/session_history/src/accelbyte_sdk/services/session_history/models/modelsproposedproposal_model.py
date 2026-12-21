# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsProposedProposal:
    backfill_id: str | None = None
    proposal_id: str | None = None
    status: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsProposedProposal":
        return cls(
            backfill_id=d.get("BackfillID"),
            proposal_id=d.get("ProposalID"),
            status=d.get("Status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_id is not None:
            out["BackfillID"] = self.backfill_id
        if self.proposal_id is not None:
            out["ProposalID"] = self.proposal_id
        if self.status is not None:
            out["Status"] = self.status
        return out
