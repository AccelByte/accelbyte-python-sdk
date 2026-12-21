# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainimagescanfinding_model import DomainImageScanFinding


@dataclass(kw_only=True)
class ApimodelGetAppImageListV5DataItemImageScanResult:
    finding_severity_counts: dict[str, int]
    findings: list[DomainImageScanFinding]

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelGetAppImageListV5DataItemImageScanResult":
        return cls(
            finding_severity_counts=d.get("findingSeverityCounts"),
            findings=[
                DomainImageScanFinding.from_dict(x) for x in d.get("findings") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.finding_severity_counts is not None:
            out["findingSeverityCounts"] = self.finding_severity_counts
        if self.findings is not None:
            out["findings"] = [x.to_dict() for x in self.findings]
        return out
