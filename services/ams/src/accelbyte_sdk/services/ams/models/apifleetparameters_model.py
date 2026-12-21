# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apidshostconfigurationparameters_model import APIDSHostConfigurationParameters
from .apiimagedeploymentprofile_model import APIImageDeploymentProfile
from .apiregionconfig_model import APIRegionConfig
from .apifleetartifactssamplerules_model import APIFleetArtifactsSampleRules


@dataclass(kw_only=True)
class APIFleetParameters:
    """Parameters used to create or update a fleet."""

    active: bool
    """Whether the fleet is active."""
    claim_keys: list[str] | None = None
    """Claim keys clients can use to claim the fleet."""
    ds_host_configuration: APIDSHostConfigurationParameters
    fallback_fleet: str | None = None
    """Name of the fallback fleet used when this fleet is unavailable."""
    hibernate_after_period: str | None = None
    """Time before an unused on-demand fleet hibernates, for example '1h'."""
    image_deployment_profile: APIImageDeploymentProfile
    name: str
    """Name of the fleet."""
    on_demand: bool
    """Whether the fleet uses on-demand capacity."""
    regions: list[APIRegionConfig]
    """Region-specific configuration for the fleet."""
    sampling_rules: APIFleetArtifactsSampleRules | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetParameters":
        return cls(
            active=d.get("active"),
            claim_keys=d.get("claimKeys", []),
            ds_host_configuration=APIDSHostConfigurationParameters.from_dict(
                d["dsHostConfiguration"]
            )
            if d.get("dsHostConfiguration")
            else None,
            fallback_fleet=d.get("fallbackFleet"),
            hibernate_after_period=d.get("hibernateAfterPeriod"),
            image_deployment_profile=APIImageDeploymentProfile.from_dict(
                d["imageDeploymentProfile"]
            )
            if d.get("imageDeploymentProfile")
            else None,
            name=d.get("name"),
            on_demand=d.get("onDemand"),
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
        if self.image_deployment_profile is not None:
            out["imageDeploymentProfile"] = self.image_deployment_profile.to_dict()
        if self.name is not None:
            out["name"] = self.name
        if self.on_demand is not None:
            out["onDemand"] = self.on_demand
        if self.regions is not None:
            out["regions"] = [x.to_dict() for x in self.regions]
        if self.sampling_rules is not None:
            out["samplingRules"] = self.sampling_rules.to_dict()
        return out
