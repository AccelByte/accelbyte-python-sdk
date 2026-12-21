# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apidshostconfiguration_model import APIDSHostConfiguration
from .apiimagedeploymentprofile_model import APIImageDeploymentProfile
from .apiregionconfig_model import APIRegionConfig
from .apifleetartifactssamplerules_model import APIFleetArtifactsSampleRules


@dataclass(kw_only=True)
class APIFleetGetResponse:
    """Detailed fleet configuration and status information."""

    active: bool
    """Whether the fleet is active."""
    claim_keys: list[str]
    """Claim keys clients can use to claim the fleet."""
    ds_host_configuration: APIDSHostConfiguration
    fallback_fleet: str
    """Name of the fallback fleet used when this fleet is unavailable."""
    hibernate_after_period: str | None = None
    """Time before the system hibernates an unused on-demand fleet, for example `1h`."""
    id_: str
    """Unique identifier for the fleet."""
    image_deployment_profile: APIImageDeploymentProfile
    is_local: bool
    """Whether the fleet is a local fleet."""
    name: str
    """Name of the fleet."""
    on_demand: bool
    """Whether the fleet uses on-demand capacity."""
    primary_fleet: str
    """Name of the primary fleet associated with this fleet."""
    regions: list[APIRegionConfig]
    """Region-specific configuration for the fleet."""
    sampling_rules: APIFleetArtifactsSampleRules

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetGetResponse":
        return cls(
            active=d.get("active"),
            claim_keys=d.get("claimKeys", []),
            ds_host_configuration=APIDSHostConfiguration.from_dict(
                d["dsHostConfiguration"]
            )
            if d.get("dsHostConfiguration")
            else None,
            fallback_fleet=d.get("fallbackFleet"),
            hibernate_after_period=d.get("hibernateAfterPeriod"),
            id_=d.get("id"),
            image_deployment_profile=APIImageDeploymentProfile.from_dict(
                d["imageDeploymentProfile"]
            )
            if d.get("imageDeploymentProfile")
            else None,
            is_local=d.get("isLocal"),
            name=d.get("name"),
            on_demand=d.get("onDemand"),
            primary_fleet=d.get("primaryFleet"),
            regions=[APIRegionConfig.from_dict(x) for x in d.get("regions") or []],
            sampling_rules=APIFleetArtifactsSampleRules.from_dict(d["samplingRules"])
            if d.get("samplingRules")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.claim_keys is not None:
            out["claimKeys"] = self.claim_keys
        if self.ds_host_configuration is not None:
            out["dsHostConfiguration"] = self.ds_host_configuration.to_dict()
        if self.fallback_fleet is not None:
            out["fallbackFleet"] = self.fallback_fleet
        if self.hibernate_after_period is not None:
            out["hibernateAfterPeriod"] = self.hibernate_after_period
        if self.id_ is not None:
            out["id"] = self.id_
        if self.image_deployment_profile is not None:
            out["imageDeploymentProfile"] = self.image_deployment_profile.to_dict()
        if self.is_local is not None:
            out["isLocal"] = self.is_local
        if self.name is not None:
            out["name"] = self.name
        if self.on_demand is not None:
            out["onDemand"] = self.on_demand
        if self.primary_fleet is not None:
            out["primaryFleet"] = self.primary_fleet
        if self.regions is not None:
            out["regions"] = [x.to_dict() for x in self.regions]
        if self.sampling_rules is not None:
            out["samplingRules"] = self.sampling_rules.to_dict()
        return out
