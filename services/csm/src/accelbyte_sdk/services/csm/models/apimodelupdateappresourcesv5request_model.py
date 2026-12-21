# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelautoscalingrequest_model import ApimodelAutoscalingRequest
from .apimodelcpurequest_model import ApimodelCPURequest
from .apimodelmemoryrequest_model import ApimodelMemoryRequest
from .apimodelreplicarequest_model import ApimodelReplicaRequest


@dataclass(kw_only=True)
class ApimodelUpdateAppResourcesV5Request:
    autoscaling: ApimodelAutoscalingRequest
    cpu: ApimodelCPURequest | None = None
    memory: ApimodelMemoryRequest | None = None
    replica: ApimodelReplicaRequest | None = None
    vm_sharing_configuration: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelUpdateAppResourcesV5Request":
        return cls(
            autoscaling=ApimodelAutoscalingRequest.from_dict(d["autoscaling"])
            if d.get("autoscaling")
            else None,
            cpu=ApimodelCPURequest.from_dict(d["cpu"]) if d.get("cpu") else None,
            memory=ApimodelMemoryRequest.from_dict(d["memory"])
            if d.get("memory")
            else None,
            replica=ApimodelReplicaRequest.from_dict(d["replica"])
            if d.get("replica")
            else None,
            vm_sharing_configuration=d.get("vmSharingConfiguration"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.autoscaling is not None:
            out["autoscaling"] = self.autoscaling.to_dict()
        if self.cpu is not None:
            out["cpu"] = self.cpu.to_dict()
        if self.memory is not None:
            out["memory"] = self.memory.to_dict()
        if self.replica is not None:
            out["replica"] = self.replica.to_dict()
        if self.vm_sharing_configuration is not None:
            out["vmSharingConfiguration"] = self.vm_sharing_configuration
        return out
