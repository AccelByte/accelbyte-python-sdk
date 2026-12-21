# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Requirement:
    """System requirements for running an application."""

    additionals: str | None = None
    """Additional requirements, maximum 255 characters."""
    direct_x_version: str | None = None
    """DirectX version, max length is 255"""
    disk_space: str | None = None
    """Disk space, max length is 255"""
    graphics: str | None = None
    """Graphics, max length is 255"""
    label: str
    """Requirement tier. Valid values: minimum, recommended."""
    os_version: str | None = None
    """OS version, max length is 255"""
    processor: str | None = None
    """Processor, max length is 255"""
    ram: str | None = None
    """RAM, max length is 255"""
    sound_card: str | None = None
    """Sound card, max length is 255"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Requirement":
        return cls(
            additionals=d.get("additionals"),
            direct_x_version=d.get("directXVersion"),
            disk_space=d.get("diskSpace"),
            graphics=d.get("graphics"),
            label=d.get("label"),
            os_version=d.get("osVersion"),
            processor=d.get("processor"),
            ram=d.get("ram"),
            sound_card=d.get("soundCard"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additionals is not None:
            out["additionals"] = self.additionals
        if self.direct_x_version is not None:
            out["directXVersion"] = self.direct_x_version
        if self.disk_space is not None:
            out["diskSpace"] = self.disk_space
        if self.graphics is not None:
            out["graphics"] = self.graphics
        if self.label is not None:
            out["label"] = self.label
        if self.os_version is not None:
            out["osVersion"] = self.os_version
        if self.processor is not None:
            out["processor"] = self.processor
        if self.ram is not None:
            out["ram"] = self.ram
        if self.sound_card is not None:
            out["soundCard"] = self.sound_card
        return out
