# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsdeletebulkleaderboardfailedresp_model import (
    ModelsDeleteBulkLeaderboardFailedResp,
)
from .modelsdeletebulkleaderboardsuccessresp_model import (
    ModelsDeleteBulkLeaderboardSuccessResp,
)


@dataclass(kw_only=True)
class ModelsDeleteBulkLeaderboardsResp:
    """Response from a bulk leaderboard delete operation, listing both successful and failed deletions."""

    failed: list[ModelsDeleteBulkLeaderboardFailedResp]
    """Entries for leaderboards the delete operation could not remove, each with a failure reason."""
    success: list[ModelsDeleteBulkLeaderboardSuccessResp]
    """Leaderboards that were successfully deleted."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDeleteBulkLeaderboardsResp":
        return cls(
            failed=[
                ModelsDeleteBulkLeaderboardFailedResp.from_dict(x)
                for x in d.get("failed") or []
            ],
            success=[
                ModelsDeleteBulkLeaderboardSuccessResp.from_dict(x)
                for x in d.get("success") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed is not None:
            out["failed"] = [x.to_dict() for x in self.failed]
        if self.success is not None:
            out["success"] = [x.to_dict() for x in self.success]
        return out
