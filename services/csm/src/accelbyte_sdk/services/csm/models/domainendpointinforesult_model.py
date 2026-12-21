# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainendpoint_model import DomainEndpoint


@dataclass(kw_only=True)
class DomainEndpointInfoResult:
    endpoints: list[DomainEndpoint]
    has_api_spec: bool
    has_grpc_reflection: bool
    is_app_running: bool
    maximum_selectable_endpoints: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DomainEndpointInfoResult":
        return cls(
            endpoints=[DomainEndpoint.from_dict(x) for x in d.get("endpoints") or []],
            has_api_spec=d.get("hasAPISpec"),
            has_grpc_reflection=d.get("hasGRPCReflection"),
            is_app_running=d.get("isAppRunning"),
            maximum_selectable_endpoints=d.get("maximumSelectableEndpoints"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.endpoints is not None:
            out["endpoints"] = [x.to_dict() for x in self.endpoints]
        if self.has_api_spec is not None:
            out["hasAPISpec"] = self.has_api_spec
        if self.has_grpc_reflection is not None:
            out["hasGRPCReflection"] = self.has_grpc_reflection
        if self.is_app_running is not None:
            out["isAppRunning"] = self.is_app_running
        if self.maximum_selectable_endpoints is not None:
            out["maximumSelectableEndpoints"] = self.maximum_selectable_endpoints
        return out
