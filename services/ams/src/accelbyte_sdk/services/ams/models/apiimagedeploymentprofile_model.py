# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiportconfiguration_model import APIPortConfiguration
from .apitimeout_model import APITimeout


@dataclass(kw_only=True)
class APIImageDeploymentProfile:
    """Deployment settings used to run an image."""

    command_line: str
    """Command line used when launching the image."""
    image_id: str
    """Unique identifier for the image to deploy."""
    port_configurations: list[APIPortConfiguration]
    """Port configurations exposed by the deployed image."""
    timeout: APITimeout | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIImageDeploymentProfile":
        return cls(
            command_line=d.get("commandLine"),
            image_id=d.get("imageId"),
            port_configurations=[
                APIPortConfiguration.from_dict(x)
                for x in d.get("portConfigurations") or []
            ],
            timeout=APITimeout.from_dict(d["timeout"]) if d.get("timeout") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.command_line is not None:
            out["commandLine"] = self.command_line
        if self.image_id is not None:
            out["imageId"] = self.image_id
        if self.port_configurations is not None:
            out["portConfigurations"] = [x.to_dict() for x in self.port_configurations]
        if self.timeout is not None:
            out["timeout"] = self.timeout.to_dict()
        return out
