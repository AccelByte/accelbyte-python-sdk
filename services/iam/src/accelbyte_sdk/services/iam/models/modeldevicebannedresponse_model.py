# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeldevicebanresponse_model import ModelDeviceBanResponse
from .accountcommonpaginationv1_model import AccountcommonPaginationV1


@dataclass(kw_only=True)
class ModelDeviceBannedResponse:
    """List of banned devices."""

    data: list[ModelDeviceBanResponse]
    """List of device ban entries."""
    paging: AccountcommonPaginationV1

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceBannedResponse":
        return cls(
            data=[ModelDeviceBanResponse.from_dict(x) for x in d.get("data") or []],
            paging=AccountcommonPaginationV1.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
