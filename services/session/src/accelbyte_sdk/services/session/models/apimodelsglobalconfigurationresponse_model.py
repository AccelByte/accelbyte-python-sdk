# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsGlobalConfigurationResponse:
    """Global configuration settings for the session service."""

    metric_excluded_namespaces: list[str] | None = None
    """List of namespaces excluded from session service metrics collection."""
    region_retry_mapping: dict[str, str]
    """Mapping of primary regions to their fallback region lists for DS failover."""
    region_url_mapping: list[str]
    """List of region-to-URL mappings for DS provider endpoints."""
    test_game_mode: str
    """Game mode identifier used in test environments."""
    test_region_url_mapping: list[str]
    """List of region-to-URL mappings used in test environments."""
    test_target_user_i_ds: list[str]
    """List of AccelByte user IDs targeted for testing."""
    updated_at: str
    """Timestamp when the global configuration was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsGlobalConfigurationResponse":
        return cls(
            metric_excluded_namespaces=d.get("metricExcludedNamespaces", []),
            region_retry_mapping=d.get("regionRetryMapping"),
            region_url_mapping=d.get("regionURLMapping", []),
            test_game_mode=d.get("testGameMode"),
            test_region_url_mapping=d.get("testRegionURLMapping", []),
            test_target_user_i_ds=d.get("testTargetUserIDs", []),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metric_excluded_namespaces is not None:
            out["metricExcludedNamespaces"] = self.metric_excluded_namespaces
        if self.region_retry_mapping is not None:
            out["regionRetryMapping"] = self.region_retry_mapping
        if self.region_url_mapping is not None:
            out["regionURLMapping"] = self.region_url_mapping
        if self.test_game_mode is not None:
            out["testGameMode"] = self.test_game_mode
        if self.test_region_url_mapping is not None:
            out["testRegionURLMapping"] = self.test_region_url_mapping
        if self.test_target_user_i_ds is not None:
            out["testTargetUserIDs"] = self.test_target_user_i_ds
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
