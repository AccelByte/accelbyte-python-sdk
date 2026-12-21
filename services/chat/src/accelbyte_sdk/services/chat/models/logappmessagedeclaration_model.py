# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LogAppMessageDeclaration:
    """Service log message declaration with code and categorisation metadata."""

    attributes: list[str]
    """Additional context attributes the log message carries."""
    code: str
    """Numeric code identifying the log message type."""
    code_name: str
    """Human-readable name for the log message code."""
    section: str
    """Log message section or module identifier."""
    service: str
    """Service name that generated this log message."""
    text: str
    """Human-readable log message text."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LogAppMessageDeclaration":
        return cls(
            attributes=d.get("Attributes", []),
            code=d.get("Code"),
            code_name=d.get("CodeName"),
            section=d.get("Section"),
            service=d.get("Service"),
            text=d.get("Text"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["Attributes"] = self.attributes
        if self.code is not None:
            out["Code"] = self.code
        if self.code_name is not None:
            out["CodeName"] = self.code_name
        if self.section is not None:
            out["Section"] = self.section
        if self.service is not None:
            out["Service"] = self.service
        if self.text is not None:
            out["Text"] = self.text
        return out
