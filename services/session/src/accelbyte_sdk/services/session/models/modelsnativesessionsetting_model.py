# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsNativeSessionSetting:
    """Native platform session synchronization settings for a session configuration."""

    psn_disable_system_ui_menu: list[str] | None = None
    """List of PlayStation system UI menu items to disable for this session."""
    psn_service_label: int
    """PlayStation Network service label identifying the multiplayer service."""
    psn_supported_platforms: list[str] | None = None
    """List of PlayStation platforms that support this session type."""
    session_title: str
    """Title displayed for this session in native platform interfaces."""
    should_sync: bool | None = None
    """Whether the service synchronizes the session with native platform systems. Defaults to false."""
    xbox_allow_cross_platform: bool
    """Whether cross-platform play applies to Xbox sessions. Defaults to false."""
    xbox_sandbox_id: str
    """Xbox Live sandbox identifier for this session."""
    xbox_service_config_id: str
    """Xbox Live service configuration ID for multiplayer sessions."""
    xbox_session_template_name: str
    """Name of the Xbox Live session template used for this session."""
    xbox_title_id: str
    """Xbox Live title ID for this game."""
    active_platforms: list[str] | None = None
    """Platforms to sync native sessions to. Allowed values: PSN, XBOX, STEAM. Empty means all platforms are active."""
    localized_session_name: dict[str, Any] | None = None
    """Map of locale codes to localized session names for native platform display."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsNativeSessionSetting":
        return cls(
            psn_disable_system_ui_menu=d.get("PSNDisableSystemUIMenu", []),
            psn_service_label=d.get("PSNServiceLabel"),
            psn_supported_platforms=d.get("PSNSupportedPlatforms", []),
            session_title=d.get("SessionTitle"),
            should_sync=d.get("ShouldSync"),
            xbox_allow_cross_platform=d.get("XboxAllowCrossPlatform"),
            xbox_sandbox_id=d.get("XboxSandboxID"),
            xbox_service_config_id=d.get("XboxServiceConfigID"),
            xbox_session_template_name=d.get("XboxSessionTemplateName"),
            xbox_title_id=d.get("XboxTitleID"),
            active_platforms=d.get("activePlatforms", []),
            localized_session_name=d.get("localizedSessionName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.psn_disable_system_ui_menu is not None:
            out["PSNDisableSystemUIMenu"] = self.psn_disable_system_ui_menu
        if self.psn_service_label is not None:
            out["PSNServiceLabel"] = self.psn_service_label
        if self.psn_supported_platforms is not None:
            out["PSNSupportedPlatforms"] = self.psn_supported_platforms
        if self.session_title is not None:
            out["SessionTitle"] = self.session_title
        if self.should_sync is not None:
            out["ShouldSync"] = self.should_sync
        if self.xbox_allow_cross_platform is not None:
            out["XboxAllowCrossPlatform"] = self.xbox_allow_cross_platform
        if self.xbox_sandbox_id is not None:
            out["XboxSandboxID"] = self.xbox_sandbox_id
        if self.xbox_service_config_id is not None:
            out["XboxServiceConfigID"] = self.xbox_service_config_id
        if self.xbox_session_template_name is not None:
            out["XboxSessionTemplateName"] = self.xbox_session_template_name
        if self.xbox_title_id is not None:
            out["XboxTitleID"] = self.xbox_title_id
        if self.active_platforms is not None:
            out["activePlatforms"] = self.active_platforms
        if self.localized_session_name is not None:
            out["localizedSessionName"] = self.localized_session_name
        return out
