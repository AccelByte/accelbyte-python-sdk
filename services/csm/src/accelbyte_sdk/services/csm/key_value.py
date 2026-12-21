# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCreateKeyValueCredentialRequest,
    ApimodelCreateKeyValueCredentialResponse,
    ApimodelGetIntegrationAppKeyValueResponse,
    ApimodelIntegrateAppKeyValueRequest,
    ApimodelIntegrateAppKeyValueResponse,
    ApimodelKeyValueResourceListResponse,
    ApimodelKeyValueResourceResponse,
    ApimodelListIntegratedAppsKeyValueResponse,
    DomainKeyValueClusterConfig,
    DomainKeyValueResourceConfiguration,
    DomainKeyValueUpdateConfiguration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminKeyValueResource:
    """Admin key-value endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create_credentials(
        self,
        *,
        app: str,
        body: ApimodelCreateKeyValueCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelCreateKeyValueCredentialResponse]:
        """Generates a Key-Value credential for an integrated Extend app

        Generates a new credential for an Extend app that is already integrated with a Key-Value cluster.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CREDENTIALS [CREATE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/keyvalue/credentials"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelCreateKeyValueCredentialResponse.from_dict)

    async def get_integration(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelGetIntegrationAppKeyValueResponse]:
        """Retrieves an Extend app's Key-Value integration

        Get integration of an extend app with a cluster.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:INTEGRATE [READ]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/keyvalue/integrations"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetIntegrationAppKeyValueResponse.from_dict)

    async def create_integration(
        self,
        *,
        app: str,
        body: ApimodelIntegrateAppKeyValueRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelIntegrateAppKeyValueResponse]:
        """Integrates an Extend app with a Key-Value cluster

        Integrate an Extend App with an existing KeyValue cluster. Injects REDIS_HOST, REDIS_PORT, REDIS_USERNAME, REDIS_PASSWORD to the app config.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:INTEGRATE [CREATE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/keyvalue/integrations"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelIntegrateAppKeyValueResponse.from_dict)

    async def delete_integration(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes an Extend app's Key-Value integration

        Remove integration of an extend app with a cluster. Removes key-value env/secret from app, deletes credential and AWS user.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:INTEGRATE [DELETE]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/apps/{app}/keyvalue/integrations"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_cluster(
        self,
        *,
        resource_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelKeyValueResourceResponse]:
        """Retrieves Key-Value cluster information

        Get Key-Value cluster information returns the Key-Value cluster related information by given studio/publisher namespace.

        status field - indicates the Key-Value cluster status.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [READ]

        Args:
            namespace: Studio name
            resource_id: Identifier of the Key-Value cluster to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/cluster/{resourceId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resourceId", resource_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelKeyValueResourceResponse.from_dict)

    async def list_clusters(
        self,
        *,
        refresh: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelKeyValueResourceListResponse]:
        """Lists Key-Value clusters

        List Key-Value clusters by studio/publisher namespace.
        If `refresh=true`, the service will sync cluster status from the provider (cached).

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [READ]

        Args:
            namespace: Studio name
            refresh: Refresh status from provider
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if refresh is not None:
            builder = builder.with_query_param("refresh", refresh)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelKeyValueResourceListResponse.from_dict)

    async def create_cluster(
        self,
        *,
        body: DomainKeyValueResourceConfiguration | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelKeyValueResourceResponse]:
        """Creates Key-Value Cluster

        Provisions a Key-Value cluster (AWS Valkey Serverless) for use by Extend apps in the game namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [CREATE]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/clusters"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelKeyValueResourceResponse.from_dict)

    async def get_limit_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[DomainKeyValueClusterConfig]:
        """Retrieves Key-Value cluster limit configuration

        Get Key-Value cluster limit config.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [READ]

        Args:
            namespace: Studio name
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/clusters/limitconfig"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DomainKeyValueClusterConfig.from_dict)

    async def update_cluster(
        self,
        *,
        resource_id: str,
        body: DomainKeyValueUpdateConfiguration | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelKeyValueResourceResponse]:
        """Updates Key-Value cluster configuration

        Update Key-Value cluster configuration (maxDataStorageGB, maxECPUPerSecond, profileName).
        Only allowed when cluster status is AVAILABLE. Process is asynchronous; poll Get Cluster for updated status.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [UPDATE]

        Args:
            namespace: Studio name
            resource_id: Identifier of the Key-Value cluster to update.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/clusters/{resourceId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resourceId", resource_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelKeyValueResourceResponse.from_dict)

    async def delete_cluster(
        self,
        *,
        resource_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelKeyValueResourceResponse]:
        """Deletes the Key-Value cluster

        Delete Key-Value cluster. Only allowed when cluster status is AVAILABLE or CREATE-FAILED.
        Force-deletes all active integrations. Returns resource with status DELETING.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [DELETE]

        Args:
            namespace: Studio name
            resource_id: Identifier of the Key-Value cluster to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/clusters/{resourceId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resourceId", resource_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelKeyValueResourceResponse.from_dict)

    async def list_integrations(
        self,
        *,
        resource_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelListIntegratedAppsKeyValueResponse]:
        """Lists Extend apps integrated with a Key-Value cluster

        Lists the Extend apps integrated with a specific Key-Value cluster in the given namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:KEYVALUE:CLUSTERS [READ]

        Args:
            namespace: Studio name
            resource_id: Identifier of the Key-Value cluster whose integrated apps are listed.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v2/admin/namespaces/{namespace}/keyvalue/{resourceId}/integrations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resourceId", resource_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelListIntegratedAppsKeyValueResponse.from_dict)
