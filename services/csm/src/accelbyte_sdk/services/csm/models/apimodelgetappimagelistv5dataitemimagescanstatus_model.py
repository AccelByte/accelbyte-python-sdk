# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelGetAppImageListV5DataItemImageScanStatus:
    description: str | None = None
    status: str

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelGetAppImageListV5DataItemImageScanStatus":
        return cls(
            description=d.get("description"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.status is not None:
            out["status"] = self.status
        return out
