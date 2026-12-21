# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XsollaPaywallConfig:
    """UI configuration for the Xsolla paywall widget."""

    device: str
    """Device type for the paywall UI. Valid values: DESKTOP, MOBILE."""
    show_close_button: bool
    """Whether to show the close button in the paywall."""
    size: str
    """Size of the paywall UI. Valid values: LARGE, MEDIUM, SMALL."""
    theme: str
    """Theme of the paywall UI. Valid values: DARK, DEFAULT, DEFAULT_DARK."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XsollaPaywallConfig":
        return cls(
            device=d.get("device"),
            show_close_button=d.get("showCloseButton"),
            size=d.get("size"),
            theme=d.get("theme"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.device is not None:
            out["device"] = self.device
        if self.show_close_button is not None:
            out["showCloseButton"] = self.show_close_button
        if self.size is not None:
            out["size"] = self.size
        if self.theme is not None:
            out["theme"] = self.theme
        return out
