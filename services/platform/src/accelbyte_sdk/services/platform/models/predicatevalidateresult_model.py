# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PredicateValidateResult:
    """Result of validating a predicate against a user's state."""

    matched: list[str] | None = None
    """List of values that matched the predicate."""
    predicate_name: str | None = None
    """Name of the validated predicate."""
    unmatched: list[str] | None = None
    """List of values that did not match the predicate."""
    validated: bool | None = None
    """Whether the predicate was met."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PredicateValidateResult":
        return cls(
            matched=d.get("matched", []),
            predicate_name=d.get("predicateName"),
            unmatched=d.get("unmatched", []),
            validated=d.get("validated"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.matched is not None:
            out["matched"] = self.matched
        if self.predicate_name is not None:
            out["predicateName"] = self.predicate_name
        if self.unmatched is not None:
            out["unmatched"] = self.unmatched
        if self.validated is not None:
            out["validated"] = self.validated
        return out
