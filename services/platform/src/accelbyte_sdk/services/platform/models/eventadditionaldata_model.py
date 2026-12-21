# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .additionaldataentitlement_model import AdditionalDataEntitlement


@dataclass(kw_only=True)
class EventAdditionalData:
    """Additional contextual data attached to a platform event."""

    entitlement: list[AdditionalDataEntitlement] | None = None
    """Entitlement records associated with the event."""
    purpose: str | None = None
    """Purpose or context of the event."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EventAdditionalData":
        return cls(
            entitlement=[
                AdditionalDataEntitlement.from_dict(x)
                for x in d.get("entitlement") or []
            ],
            purpose=d.get("purpose"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement is not None:
            out["entitlement"] = [x.to_dict() for x in self.entitlement]
        if self.purpose is not None:
            out["purpose"] = self.purpose
        return out
