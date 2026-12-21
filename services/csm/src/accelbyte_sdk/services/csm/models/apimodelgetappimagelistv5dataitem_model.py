# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelgetappimagelistv5dataitemimagescanresult_model import (
    ApimodelGetAppImageListV5DataItemImageScanResult,
)
from .apimodelgetappimagelistv5dataitemimagescanstatus_model import (
    ApimodelGetAppImageListV5DataItemImageScanStatus,
)


@dataclass(kw_only=True)
class ApimodelGetAppImageListV5DataItem:
    is_active: bool
    image_digest: str
    image_scan_result: ApimodelGetAppImageListV5DataItemImageScanResult | None = None
    image_scan_status: ApimodelGetAppImageListV5DataItemImageScanStatus | None = None
    image_tag: str
    size: int
    updated_at: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelGetAppImageListV5DataItem":
        return cls(
            is_active=d.get("IsActive"),
            image_digest=d.get("imageDigest"),
            image_scan_result=ApimodelGetAppImageListV5DataItemImageScanResult.from_dict(
                d["imageScanResult"]
            )
            if d.get("imageScanResult")
            else None,
            image_scan_status=ApimodelGetAppImageListV5DataItemImageScanStatus.from_dict(
                d["imageScanStatus"]
            )
            if d.get("imageScanStatus")
            else None,
            image_tag=d.get("imageTag"),
            size=d.get("size"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.image_digest is not None:
            out["imageDigest"] = self.image_digest
        if self.image_scan_result is not None:
            out["imageScanResult"] = self.image_scan_result.to_dict()
        if self.image_scan_status is not None:
            out["imageScanStatus"] = self.image_scan_status.to_dict()
        if self.image_tag is not None:
            out["imageTag"] = self.image_tag
        if self.size is not None:
            out["size"] = self.size
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
