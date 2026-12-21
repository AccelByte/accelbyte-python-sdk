# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDictionaryUpdateRequest:
    """Request to update an existing profanity dictionary entry."""

    false_negative: list[str]
    """Updated list of words to mark as false negatives."""
    false_positive: list[str]
    """Updated list of words to mark as false positives."""
    word: str
    """Updated profanity word or phrase."""
    word_type: str
    """Updated classification of the word within the profanity filter."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryUpdateRequest":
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
