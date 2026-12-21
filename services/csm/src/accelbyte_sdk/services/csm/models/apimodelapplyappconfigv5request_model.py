# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .createappparamsautoscalingrequest_model import CreateappparamsAutoscalingRequest
from .createappparamscpurequest_model import CreateappparamsCPURequest
from .createappparamsmemoryrequest_model import CreateappparamsMemoryRequest
from .apimodelapplypermissionitem_model import ApimodelApplyPermissionItem
from .createappparamsreplicarequest_model import CreateappparamsReplicaRequest
from .apimodelapplyconfigitem_model import ApimodelApplyConfigItem


@dataclass(kw_only=True)
class ApimodelApplyAppConfigV5Request:
    autoscaling: CreateappparamsAutoscalingRequest | None = None
    cpu: CreateappparamsCPURequest | None = None
    description: str | None = None
    memory: CreateappparamsMemoryRequest | None = None
    permissions: list[ApimodelApplyPermissionItem] | None = None
    replica: CreateappparamsReplicaRequest | None = None
    scenario: str
    secrets: list[ApimodelApplyConfigItem] | None = None
    variables: list[ApimodelApplyConfigItem] | None = None
    vm_sharing_configuration: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelApplyAppConfigV5Request":
        return cls(
            autoscaling=CreateappparamsAutoscalingRequest.from_dict(d["autoscaling"])
            if d.get("autoscaling")
            else None,
            cpu=CreateappparamsCPURequest.from_dict(d["cpu"]) if d.get("cpu") else None,
            description=d.get("description"),
            memory=CreateappparamsMemoryRequest.from_dict(d["memory"])
            if d.get("memory")
            else None,
            permissions=[
                ApimodelApplyPermissionItem.from_dict(x)
                for x in d.get("permissions") or []
            ],
            replica=CreateappparamsReplicaRequest.from_dict(d["replica"])
            if d.get("replica")
            else None,
            scenario=d.get("scenario"),
            secrets=[
                ApimodelApplyConfigItem.from_dict(x) for x in d.get("secrets") or []
            ],
            variables=[
                ApimodelApplyConfigItem.from_dict(x) for x in d.get("variables") or []
            ],
            vm_sharing_configuration=d.get("vmSharingConfiguration"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.autoscaling is not None:
            out["autoscaling"] = self.autoscaling.to_dict()
        if self.cpu is not None:
            out["cpu"] = self.cpu.to_dict()
        if self.description is not None:
            out["description"] = self.description
        if self.memory is not None:
            out["memory"] = self.memory.to_dict()
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        if self.replica is not None:
            out["replica"] = self.replica.to_dict()
        if self.scenario is not None:
            out["scenario"] = self.scenario
        if self.secrets is not None:
            out["secrets"] = [x.to_dict() for x in self.secrets]
        if self.variables is not None:
            out["variables"] = [x.to_dict() for x in self.variables]
        if self.vm_sharing_configuration is not None:
            out["vmSharingConfiguration"] = self.vm_sharing_configuration
        return out
