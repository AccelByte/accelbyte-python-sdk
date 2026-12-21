# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDictionaryExportItem:
    """A single dictionary entry in the export, including its false-negative and false-positive variants."""

    false_negative: list[str] | None = None
    """List of words incorrectly excluded by the filter (false negatives)."""
    false_positive: list[str] | None = None
    """List of words incorrectly flagged by the filter (false positives)."""
    word: str
    """The profanity word or phrase."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryExportItem":
        return cls(
            false_negative=d.get("falseNegative", []),
            false_positive=d.get("falsePositive", []),
            word=d.get("word"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.false_negative is not None:
            out["falseNegative"] = self.false_negative
        if self.false_positive is not None:
            out["falsePositive"] = self.false_positive
        if self.word is not None:
            out["word"] = self.word
        return out
