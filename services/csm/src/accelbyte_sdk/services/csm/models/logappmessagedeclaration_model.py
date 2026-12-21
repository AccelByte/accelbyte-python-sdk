# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LogAppMessageDeclaration:
    """A service message declaration including its code, code name, section, service, and attribute placeholders."""

    attributes: list[str]
    """List of attribute placeholder names used in the message text."""
    code: str
    """Numeric code identifying the message."""
    code_name: str
    """Human-readable name for the message code."""
    section: str
    """Section or category the message belongs to."""
    service: str
    """Name of the service that issued the message."""
    text: str
    """Message text template, with placeholders for attributes."""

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
