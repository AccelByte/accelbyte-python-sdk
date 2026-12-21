# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelautoscalingresponse_model import ApimodelAutoscalingResponse
from .apimodelcpuresponse_model import ApimodelCPUResponse
from .apimodelmemoryresponse_model import ApimodelMemoryResponse
from .domainappredeploymentinfo_model import DomainAppRedeploymentInfo
from .apimodelreplicaresponse_model import ApimodelReplicaResponse


@dataclass(kw_only=True)
class ApimodelAppItem:
    """Extend app details, including deployment status, service URLs, and resource configuration."""

    app_id: str
    """Unique identifier for the app."""
    app_name: str
    """Name of the extend app."""
    app_repo_arn: str | None = None
    """ARN of the app's container image repository."""
    app_repo_url: str | None = None
    """URL of the app's container image repository."""
    app_status: str
    """Current deployment status of the app."""
    autoscaling: ApimodelAutoscalingResponse | None = None
    base_path: str | None = None
    """Base URL path for the app's service endpoints."""
    cpu: ApimodelCPUResponse | None = None
    created_at: str
    """Timestamp of app creation. Format: ISO 8601 (RFC 3339)."""
    deleted_at: str | None = None
    """Timestamp of app deletion, if applicable. Format: ISO 8601 (RFC 3339)."""
    deployment_created_at: str | None = None
    """Timestamp of the most recent deployment. Format: ISO 8601 (RFC 3339)."""
    deployment_id: str | None = None
    """Unique identifier of the most recent deployment."""
    deployment_image_tag: str | None = None
    """Image tag used in the most recent deployment."""
    description: str | None = None
    """Optional description of the app."""
    enable_debug_mode: bool
    game_name: str
    """Name of the game namespace the app belongs to."""
    is_resource_applied: bool
    """Whether the running deployment reflects the latest resource configuration."""
    memory: ApimodelMemoryResponse | None = None
    message: str | None = None
    """Status message with details about the current app state."""
    redeployment_info: DomainAppRedeploymentInfo | None = None
    replica: ApimodelReplicaResponse | None = None
    scenario: str
    """Extension scenario type for the app. Valid values: `function-override`, `service-extension`, `event-handler`."""
    service_public_url: str | None = None
    """Publicly accessible URL of the app's service."""
    service_url: str | None = None
    """Internal service URL for the app."""
    updated_at: str
    """Timestamp when the app was last updated. Format: ISO 8601 (RFC 3339)."""
    vm_sharing_configuration: str
    """VM sharing configuration applied to the app."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelAppItem":
        return cls(
            app_id=d.get("appId"),
            app_name=d.get("appName"),
            app_repo_arn=d.get("appRepoArn"),
            app_repo_url=d.get("appRepoUrl"),
            app_status=d.get("appStatus"),
            autoscaling=ApimodelAutoscalingResponse.from_dict(d["autoscaling"])
            if d.get("autoscaling")
            else None,
            base_path=d.get("basePath"),
            cpu=ApimodelCPUResponse.from_dict(d["cpu"]) if d.get("cpu") else None,
            created_at=d.get("createdAt"),
            deleted_at=d.get("deletedAt"),
            deployment_created_at=d.get("deploymentCreatedAt"),
            deployment_id=d.get("deploymentId"),
            deployment_image_tag=d.get("deploymentImageTag"),
            description=d.get("description"),
            enable_debug_mode=d.get("enableDebugMode"),
            game_name=d.get("gameName"),
            is_resource_applied=d.get("isResourceApplied"),
            memory=ApimodelMemoryResponse.from_dict(d["memory"])
            if d.get("memory")
            else None,
            message=d.get("message"),
            redeployment_info=DomainAppRedeploymentInfo.from_dict(d["redeploymentInfo"])
            if d.get("redeploymentInfo")
            else None,
            replica=ApimodelReplicaResponse.from_dict(d["replica"])
            if d.get("replica")
            else None,
            scenario=d.get("scenario"),
            service_public_url=d.get("servicePublicURL"),
            service_url=d.get("serviceURL"),
            updated_at=d.get("updatedAt"),
            vm_sharing_configuration=d.get("vmSharingConfiguration"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.app_repo_arn is not None:
            out["appRepoArn"] = self.app_repo_arn
        if self.app_repo_url is not None:
            out["appRepoUrl"] = self.app_repo_url
        if self.app_status is not None:
            out["appStatus"] = self.app_status
        if self.autoscaling is not None:
            out["autoscaling"] = self.autoscaling.to_dict()
        if self.base_path is not None:
            out["basePath"] = self.base_path
        if self.cpu is not None:
            out["cpu"] = self.cpu.to_dict()
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.deleted_at is not None:
            out["deletedAt"] = self.deleted_at
        if self.deployment_created_at is not None:
            out["deploymentCreatedAt"] = self.deployment_created_at
        if self.deployment_id is not None:
            out["deploymentId"] = self.deployment_id
        if self.deployment_image_tag is not None:
            out["deploymentImageTag"] = self.deployment_image_tag
        if self.description is not None:
            out["description"] = self.description
        if self.enable_debug_mode is not None:
            out["enableDebugMode"] = self.enable_debug_mode
        if self.game_name is not None:
            out["gameName"] = self.game_name
        if self.is_resource_applied is not None:
            out["isResourceApplied"] = self.is_resource_applied
        if self.memory is not None:
            out["memory"] = self.memory.to_dict()
        if self.message is not None:
            out["message"] = self.message
        if self.redeployment_info is not None:
            out["redeploymentInfo"] = self.redeployment_info.to_dict()
        if self.replica is not None:
            out["replica"] = self.replica.to_dict()
        if self.scenario is not None:
            out["scenario"] = self.scenario
        if self.service_public_url is not None:
            out["servicePublicURL"] = self.service_public_url
        if self.service_url is not None:
            out["serviceURL"] = self.service_url
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.vm_sharing_configuration is not None:
            out["vmSharingConfiguration"] = self.vm_sharing_configuration
        return out
