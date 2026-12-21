# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AcceptAgreementResponse:
    """Result of an agreement acceptance, indicating whether the user is now compliant with all required policies."""

    comply: bool
    """Eligibility Status after Accept Agreement"""
    proceed: bool
    """DEPRECATED the name is not clear, changed with comply"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AcceptAgreementResponse":
        return cls(
            comply=d.get("comply"),
            proceed=d.get("proceed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.comply is not None:
            out["comply"] = self.comply
        if self.proceed is not None:
            out["proceed"] = self.proceed
        return out
