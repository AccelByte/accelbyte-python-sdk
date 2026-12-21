# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .predicatevalidateresult_model import PredicateValidateResult


@dataclass(kw_only=True)
class ConditionGroupValidateResult:
    """Validation result for a condition group, including per-predicate pass/fail details."""

    predicate_validate_results: list[PredicateValidateResult] | None = None
    """Per-predicate validation results for each predicate in the group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ConditionGroupValidateResult":
        return cls(
            predicate_validate_results=[
                PredicateValidateResult.from_dict(x)
                for x in d.get("predicateValidateResults") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.predicate_validate_results is not None:
            out["predicateValidateResults"] = [
                x.to_dict() for x in self.predicate_validate_results
            ]
        return out
