# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .domainallowedinterceptedport_model import DomainAllowedInterceptedPort
from .domaindebugpod_model import DomainDebugPod
from .domainexposedservice_model import DomainExposedService


@dataclass(kw_only=True)
class ApimodelAppDebugInfoResponse:
    allowed_intercepted_ports: list[DomainAllowedInterceptedPort]
    app_status: str
    debug_pods: list[DomainDebugPod]
    exposed_services: list[DomainExposedService]
    is_debug_mode_enabled: bool
    is_debug_session_connected: bool

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelAppDebugInfoResponse":
        return cls(
            allowed_intercepted_ports=[
                DomainAllowedInterceptedPort.from_dict(x)
                for x in d.get("allowedInterceptedPorts") or []
            ],
            app_status=d.get("appStatus"),
            debug_pods=[DomainDebugPod.from_dict(x) for x in d.get("debugPods") or []],
            exposed_services=[
                DomainExposedService.from_dict(x)
                for x in d.get("exposedServices") or []
            ],
            is_debug_mode_enabled=d.get("isDebugModeEnabled"),
            is_debug_session_connected=d.get("isDebugSessionConnected"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_intercepted_ports is not None:
            out["allowedInterceptedPorts"] = [
                x.to_dict() for x in self.allowed_intercepted_ports
            ]
        if self.app_status is not None:
            out["appStatus"] = self.app_status
        if self.debug_pods is not None:
            out["debugPods"] = [x.to_dict() for x in self.debug_pods]
        if self.exposed_services is not None:
            out["exposedServices"] = [x.to_dict() for x in self.exposed_services]
        if self.is_debug_mode_enabled is not None:
            out["isDebugModeEnabled"] = self.is_debug_mode_enabled
        if self.is_debug_session_connected is not None:
            out["isDebugSessionConnected"] = self.is_debug_session_connected
        return out
