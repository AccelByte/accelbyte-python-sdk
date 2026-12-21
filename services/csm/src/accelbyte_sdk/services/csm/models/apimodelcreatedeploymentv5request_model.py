# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelCreateDeploymentV5Request:
    image_tag: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCreateDeploymentV5Request":
        return cls(
            image_tag=d.get("imageTag"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.image_tag is not None:
            out["imageTag"] = self.image_tag
        return out
