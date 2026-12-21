# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsdictionarychild_model import ModelsDictionaryChild


@dataclass(kw_only=True)
class ModelsDictionaryWithChildren:
    """A profanity dictionary entry including its false-negative and false-positive variants."""

    false_negatives: list[ModelsDictionaryChild] | None = None
    """List of variant entries marked as false negatives."""
    false_positives: list[ModelsDictionaryChild] | None = None
    """List of variant entries marked as false positives."""
    id_: str
    """Unique identifier for the dictionary entry."""
    namespace: str
    """Namespace the dictionary entry belongs to."""
    parent_id: str | None = None
    """Identifier of the parent dictionary entry, if this word is a variant."""
    word: str
    """The profanity word or phrase."""
    word_type: str
    """Classification of the word within the profanity filter."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryWithChildren":
        return cls(
            false_negatives=[
                ModelsDictionaryChild.from_dict(x)
                for x in d.get("falseNegatives") or []
            ],
            false_positives=[
                ModelsDictionaryChild.from_dict(x)
                for x in d.get("falsePositives") or []
            ],
            id_=d.get("id"),
            namespace=d.get("namespace"),
            parent_id=d.get("parentId"),
            word=d.get("word"),
            word_type=d.get("wordType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.false_negatives is not None:
            out["falseNegatives"] = [x.to_dict() for x in self.false_negatives]
        if self.false_positives is not None:
            out["falsePositives"] = [x.to_dict() for x in self.false_positives]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_id is not None:
            out["parentId"] = self.parent_id
        if self.word is not None:
            out["word"] = self.word
        if self.word_type is not None:
            out["wordType"] = self.word_type
        return out
