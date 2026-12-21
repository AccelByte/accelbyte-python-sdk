# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DomainFinding:
    affected_endpoint: str
    cvss_score: float
    id_: str
    severity: str
    title: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainFinding":
        return cls(
            affected_endpoint=d.get("affected_endpoint"),
            cvss_score=d.get("cvss_score"),
            id_=d.get("id"),
            severity=d.get("severity"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.affected_endpoint is not None:
            out["affected_endpoint"] = self.affected_endpoint
        if self.cvss_score is not None:
            out["cvss_score"] = self.cvss_score
        if self.id_ is not None:
            out["id"] = self.id_
        if self.severity is not None:
            out["severity"] = self.severity
        if self.title is not None:
            out["title"] = self.title
        return out
