# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDictionaryChild:
    """A variant or child entry of a profanity dictionary word."""

    id_: str
    """Unique identifier for the dictionary child entry."""
    word: str
    """The variant word or phrase."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryChild":
        return cls(
            id_=d.get("id"),
            word=d.get("word"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.word is not None:
            out["word"] = self.word
        return out
