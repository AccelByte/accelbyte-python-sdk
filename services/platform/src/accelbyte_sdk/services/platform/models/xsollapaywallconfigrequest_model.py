# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XsollaPaywallConfigRequest:
    """Request to update the Xsolla paywall widget configuration."""

    device: str | None = None
    """Payment UI device type, DESKTOP for default"""
    show_close_button: bool | None = None
    """Whether to show a Close button in pay station. false by default"""
    size: str | None = None
    """Payment UI size, MEDIUM for default."""
    theme: str | None = None
    """Payment UI theme, DEFAULT for default."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XsollaPaywallConfigRequest":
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
