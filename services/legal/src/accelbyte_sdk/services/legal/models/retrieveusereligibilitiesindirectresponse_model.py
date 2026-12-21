# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RetrieveUserEligibilitiesIndirectResponse:
    """Compliance status for a user checked indirectly via a third-party platform."""

    is_comply: bool
    """Whether the user has complied with all required policies."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "RetrieveUserEligibilitiesIndirectResponse":
        return cls(
            is_comply=d.get("isComply"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_comply is not None:
            out["isComply"] = self.is_comply
        return out
