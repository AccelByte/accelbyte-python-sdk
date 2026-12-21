# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMessageResultWithAttributes:
    """Result of a message processing operation, including profanity filter attributes."""

    action: str
    """Action taken on the message by the profanity filter."""
    attributes: dict[str, Any] | None = None
    """Additional attributes from the profanity filter."""
    cencored_words: list[str] | None = None
    """Words censored from the message."""
    classifications: list[str] | None = None
    """List of profanity classifications applied to the message."""
    final_message: str
    """Message text after profanity filtering."""
    id_: str
    """Unique identifier for the message."""
    reference_id: str | None = None
    """Reference identifier linking this result to the original message request."""
    timestamp: int
    """Unix timestamp in milliseconds of message processing."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMessageResultWithAttributes":
        return cls(
            action=d.get("action"),
            attributes=d.get("attributes"),
            cencored_words=d.get("cencoredWords", []),
            classifications=d.get("classifications", []),
            final_message=d.get("finalMessage"),
            id_=d.get("id"),
            reference_id=d.get("referenceId"),
            timestamp=d.get("timestamp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.cencored_words is not None:
            out["cencoredWords"] = self.cencored_words
        if self.classifications is not None:
            out["classifications"] = self.classifications
        if self.final_message is not None:
            out["finalMessage"] = self.final_message
        if self.id_ is not None:
            out["id"] = self.id_
        if self.reference_id is not None:
            out["referenceId"] = self.reference_id
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        return out
