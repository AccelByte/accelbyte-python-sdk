# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ServiceImportConfigResponse:
    """Summary of the results from importing achievement configuration data."""

    failed_configs: list[str]
    """Configuration entries that failed to import."""
    ignored_configs: list[str]
    """Configuration entries the import process skipped."""
    new_configs: list[str]
    """Configuration entries created during import."""
    replaced_configs: list[str]
    """Configuration entries replaced during import."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ServiceImportConfigResponse":
        return cls(
            failed_configs=d.get("failedConfigs", []),
            ignored_configs=d.get("ignoredConfigs", []),
            new_configs=d.get("newConfigs", []),
            replaced_configs=d.get("replacedConfigs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed_configs is not None:
            out["failedConfigs"] = self.failed_configs
        if self.ignored_configs is not None:
            out["ignoredConfigs"] = self.ignored_configs
        if self.new_configs is not None:
            out["newConfigs"] = self.new_configs
        if self.replaced_configs is not None:
            out["replacedConfigs"] = self.replaced_configs
        return out
