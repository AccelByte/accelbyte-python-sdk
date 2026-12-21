# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIArtifactListResponse,
    APIArtifactURLResponse,
    APIArtifactUsageResponse,
    APIFleetArtifactsSampleRules,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminArtifactsResource:
    """Admin artifacts endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        artifact_type: str | None = None,
        count: int | None = None,
        end_date: str | None = None,
        fleet_id: str | None = None,
        image_id: str | None = None,
        max_size: int | None = None,
        min_size: int | None = None,
        offset: int | None = None,
        region: str | None = None,
        server_id: str | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        start_date: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIArtifactListResponse]:
        """Retrieves all artifacts that match the provided criteria

        Returns artifacts that match the provided search criteria. When you omit a filter, the operation does not filter results by that field.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:ARTIFACT [READ]

        Args:
            namespace: Game namespace
            artifact_type: Artifact type to include. Valid values: log, coredump.
            count: Defines the largest number of records returned in one page.
            end_date: Omit artifacts with collection dates newer than
            fleet_id: Fleet ID filter for the artifact query.
            image_id: Image ID filter for the artifact query.
            max_size: Largest artifact size to include, in bytes.
            min_size: Smallest artifact size to include, in bytes.
            offset: Number of results to skip for pagination
            region: Region filter for the artifact query.
            server_id: Server ID filter for the artifact query.
            sort_by: Field name to sort the artifact
            sort_direction: Sort order for the returned artifacts.
            start_date: Omit artifacts with collection dates older than
            status: Artifact processing status. Valid values: success, skipped_sample, skipped_usage, failed.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/artifacts"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if artifact_type is not None:
            builder = builder.with_query_param("artifactType", artifact_type)
        if count is not None:
            builder = builder.with_query_param("count", count)
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if fleet_id is not None:
            builder = builder.with_query_param("fleetID", fleet_id)
        if image_id is not None:
            builder = builder.with_query_param("imageID", image_id)
        if max_size is not None:
            builder = builder.with_query_param("maxSize", max_size)
        if min_size is not None:
            builder = builder.with_query_param("minSize", min_size)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if server_id is not None:
            builder = builder.with_query_param("serverId", server_id)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sort_direction is not None:
            builder = builder.with_query_param("sortDirection", sort_direction)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIArtifactListResponse.from_dict)

    async def bulk_delete(
        self,
        *,
        artifact_type: str | None = None,
        fleet_id: str | None = None,
        uploaded_before: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes artifacts in bulk that match any of the provided criteria

        Deletes artifacts in bulk that match the provided filters.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA [DELETE]

        Args:
            namespace: Game namespace
            artifact_type: Artifact type filter. Repeat this parameter to target more than one artifact type.
            fleet_id: Fleet ID filter. Repeat this parameter to target artifacts from more than one fleet.
            uploaded_before: Uploaded before date
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/artifacts"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if artifact_type is not None:
            builder = builder.with_query_param("artifactType", artifact_type)
        if fleet_id is not None:
            builder = builder.with_query_param("fleetId", fleet_id)
        if uploaded_before is not None:
            builder = builder.with_query_param("uploadedBefore", uploaded_before)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_usage(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIArtifactUsageResponse]:
        """Retrieves artifact storage usage for the namespace

        Retrieves artifact storage usage for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:ARTIFACT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/artifacts/usage"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIArtifactUsageResponse.from_dict)

    async def delete(
        self,
        *,
        artifact_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a specified artifact

        Deletes the specified artifact.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:ARTIFACT [DELETE]

        Args:
            artifact_id: Unique identifier for the artifact to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/artifacts/{artifactID}"
            )
            .with_bearer_token()
            .with_path_param("artifactID", artifact_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_download_url(
        self,
        *,
        artifact_id: str,
        namespace: str | None = None,
    ) -> Result[APIArtifactURLResponse]:
        """Retrieves a signed URL for a specific artifact

        Retrieves a signed URL for the specified artifact.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:ARTIFACT [READ]

        Args:
            artifact_id: Unique identifier for the artifact to download.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/artifacts/{artifactID}/url"
            )
            .with_bearer_token()
            .with_path_param("artifactID", artifact_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIArtifactURLResponse.from_dict)

    async def get_fleet_sampling_rules(
        self,
        *,
        fleet_id: str,
        namespace: str | None = None,
    ) -> Result[APIFleetArtifactsSampleRules]:
        """Returns the sampling rules for a fleet

        Retrieves artifact sampling rules for the specified fleet.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:ARTIFACT [READ]

        Args:
            fleet_id: Unique identifier for the fleet.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}/artifacts-sampling-rules"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetArtifactsSampleRules.from_dict)

    async def set_fleet_sampling_rules(
        self,
        *,
        fleet_id: str,
        body: APIFleetArtifactsSampleRules | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIFleetArtifactsSampleRules]:
        """Sets sampling rules for a fleet

        Sets artifact sampling rules for the specified fleet.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:ARTIFACT [UPDATE]

        Args:
            fleet_id: Unique identifier for the fleet whose artifact sampling rules to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/fleets/{fleetID}/artifacts-sampling-rules"
            )
            .with_bearer_token()
            .with_path_param("fleetID", fleet_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIFleetArtifactsSampleRules.from_dict)
