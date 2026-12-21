# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatImportInfo:
    """Result of a stat configuration import, categorized by outcome."""

    failed_configs: list[str]
    """Stat configurations that failed to import."""
    ignored_configs: list[str]
    """Stat configurations the import skipped because they already exist."""
    new_configs: list[str]
    """Stat configurations created as new entries during the import."""
    replaced_configs: list[str]
    """Stat configurations that replaced existing entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatImportInfo":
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
