# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsdictionarywordchanges_model import ModelsDictionaryWordChanges


@dataclass(kw_only=True)
class ModelsDictionaryImportResult:
    """Result of a profanity dictionary import operation, listing word changes."""

    words: ModelsDictionaryWordChanges

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryImportResult":
        return cls(
            words=ModelsDictionaryWordChanges.from_dict(d["words"])
            if d.get("words")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.words is not None:
            out["words"] = self.words.to_dict()
        return out
