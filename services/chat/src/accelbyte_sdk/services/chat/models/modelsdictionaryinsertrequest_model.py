# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDictionaryInsertRequest:
    """Request to add a single profanity dictionary entry."""

    false_negative: list[str]
    """List of words to mark as false negatives (incorrectly excluded by the filter)."""
    false_positive: list[str]
    """List of words to mark as false positives (incorrectly flagged by the filter)."""
    word: str
    """The profanity word or phrase to add."""
    word_type: str
    """Classification of the word within the profanity filter."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryInsertRequest":
        return cls(
            false_negative=d.get("falseNegative", []),
            false_positive=d.get("falsePositive", []),
            word=d.get("word"),
            word_type=d.get("wordType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.false_negative is not None:
            out["falseNegative"] = self.false_negative
        if self.false_positive is not None:
            out["falsePositive"] = self.false_positive
        if self.word is not None:
            out["word"] = self.word
        if self.word_type is not None:
            out["wordType"] = self.word_type
        return out
