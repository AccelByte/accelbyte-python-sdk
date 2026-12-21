# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelcsmautoscalingdefaults_model import ModelCSMAutoscalingDefaults


@dataclass(kw_only=True)
class ApimodelCSMAppLimitsV5Response:
    autoscaling: ModelCSMAutoscalingDefaults
    extend_app_cpu_limit: int
    extend_app_event_handler_cpu_limit: int
    extend_app_event_handler_memory_limit: int
    extend_app_memory_limit: int
    extend_app_replica_limit: int
    extend_app_service_extension_cpu_limit: int
    extend_app_service_extension_memory_limit: int
    extend_appe_event_handler_memory_limit: int
    max_subscriber_count: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelCSMAppLimitsV5Response":
        return cls(
            autoscaling=ModelCSMAutoscalingDefaults.from_dict(d["autoscaling"])
            if d.get("autoscaling")
            else None,
            extend_app_cpu_limit=d.get("extendAppCPULimit"),
            extend_app_event_handler_cpu_limit=d.get("extendAppEventHandlerCPULimit"),
            extend_app_event_handler_memory_limit=d.get(
                "extendAppEventHandlerMemoryLimit"
            ),
            extend_app_memory_limit=d.get("extendAppMemoryLimit"),
            extend_app_replica_limit=d.get("extendAppReplicaLimit"),
            extend_app_service_extension_cpu_limit=d.get(
                "extendAppServiceExtensionCPULimit"
            ),
            extend_app_service_extension_memory_limit=d.get(
                "extendAppServiceExtensionMemoryLimit"
            ),
            extend_appe_event_handler_memory_limit=d.get(
                "extendAppeEventHandlerMemoryLimit"
            ),
            max_subscriber_count=d.get("maxSubscriberCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.autoscaling is not None:
            out["autoscaling"] = self.autoscaling.to_dict()
        if self.extend_app_cpu_limit is not None:
            out["extendAppCPULimit"] = self.extend_app_cpu_limit
        if self.extend_app_event_handler_cpu_limit is not None:
            out[
                "extendAppEventHandlerCPULimit"
            ] = self.extend_app_event_handler_cpu_limit
        if self.extend_app_event_handler_memory_limit is not None:
            out[
                "extendAppEventHandlerMemoryLimit"
            ] = self.extend_app_event_handler_memory_limit
        if self.extend_app_memory_limit is not None:
            out["extendAppMemoryLimit"] = self.extend_app_memory_limit
        if self.extend_app_replica_limit is not None:
            out["extendAppReplicaLimit"] = self.extend_app_replica_limit
        if self.extend_app_service_extension_cpu_limit is not None:
            out[
                "extendAppServiceExtensionCPULimit"
            ] = self.extend_app_service_extension_cpu_limit
        if self.extend_app_service_extension_memory_limit is not None:
            out[
                "extendAppServiceExtensionMemoryLimit"
            ] = self.extend_app_service_extension_memory_limit
        if self.extend_appe_event_handler_memory_limit is not None:
            out[
                "extendAppeEventHandlerMemoryLimit"
            ] = self.extend_appe_event_handler_memory_limit
        if self.max_subscriber_count is not None:
            out["maxSubscriberCount"] = self.max_subscriber_count
        return out
