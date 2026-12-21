# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsImportConfigResponse:
    """Result of a configuration import operation, categorizing each namespace config by outcome."""

    failed_configs: list[str]
    """Namespace names whose configuration import failed due to errors."""
    ignored_configs: list[str]
    """Namespace names the importer skipped because the configurations had no changes."""
    new_configs: list[str]
    """Namespace names for which the importer created new configurations."""
    replaced_configs: list[str]
    """Namespace names whose existing configurations the importer replaced."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsImportConfigResponse":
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
