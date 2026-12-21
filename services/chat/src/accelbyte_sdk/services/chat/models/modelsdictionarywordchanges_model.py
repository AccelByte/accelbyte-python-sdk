# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDictionaryWordChanges:
    """Summary of changes made during a profanity dictionary import."""

    added: list[str]
    """Words that were successfully added."""
    failed: list[str]
    """Words the importer could not process due to errors."""
    ignored: list[str]
    """Words skipped during import."""
    replaced: list[str]
    """Words that replaced existing entries."""
    unchanged: list[str]
    """Words that were already present and unchanged."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDictionaryWordChanges":
        return cls(
            added=d.get("added", []),
            failed=d.get("failed", []),
            ignored=d.get("ignored", []),
            replaced=d.get("replaced", []),
            unchanged=d.get("unchanged", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.added is not None:
            out["added"] = self.added
        if self.failed is not None:
            out["failed"] = self.failed
        if self.ignored is not None:
            out["ignored"] = self.ignored
        if self.replaced is not None:
            out["replaced"] = self.replaced
        if self.unchanged is not None:
            out["unchanged"] = self.unchanged
        return out
