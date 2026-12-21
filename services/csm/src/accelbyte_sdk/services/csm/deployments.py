# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCreateDeploymentV5Request,
    ApimodelCreateDeploymentV5Response,
    ApimodelDeploymentV5DataItem,
    ApimodelListDeploymentsV5Request,
    ApimodelListDeploymentsV5Response,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminDeploymentsResource:
    """Admin deployments endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        app: str,
        body: ApimodelCreateDeploymentV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelCreateDeploymentV5Response]:
        """Create new deployment for an extend app (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:DEPLOYMENT [CREATE]&lt;/code&gt;

        Creates a new deployment for the given app + game namespace using the
        specified imageTag. The image tag MUST already exist in the app&#39;s ECR
        repository.

        Async behavior: the helm release install + status polling happen via
        the saga workflow &#34;csmv5_createDeployment&#34;. v5 does NOT enqueue the v2-era Redis worker
        message — both endpoints coexist; pick one per client.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/deployments"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelCreateDeploymentV5Response.from_dict)

    async def list(
        self,
        *,
        body: ApimodelListDeploymentsV5Request | dict[str, Any],
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelListDeploymentsV5Response]:
        """Fetches the list of deployments (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:DEPLOYMENT [READ]&lt;/code&gt;

        Filters the list of deployments for the given namespace.
        Request body: appIds, deploymentIds, statuses
        (deployment-in-progress, deployment-failed, deployment-timeout,
        deployment-running, deployment-down).

        Args:
            namespace: Game namespace
            limit: Limit
            offset: Offset
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/deployments"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelListDeploymentsV5Response.from_dict)

    async def get(
        self,
        *,
        deployment_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelDeploymentV5DataItem]:
        """Get deployment by deployment ID (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:DEPLOYMENT [READ]&lt;/code&gt;

        Get deployment information by the given deploymentID.

        Args:
            deployment_id: Deployment ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/deployments/{deploymentId}"
            )
            .with_bearer_token()
            .with_path_param("deploymentId", deployment_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelDeploymentV5DataItem.from_dict)

    async def delete(
        self,
        *,
        deployment_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Delete deployment by deployment ID (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:DEPLOYMENT [DELETE]&lt;/code&gt;

        Deletes the helm release for the deployment in the cluster,
        removes the stored release manifest, and deletes the deployment
        record. Deployments in deployment-in-progress state cannot be
        deleted (400).

        Args:
            deployment_id: Deployment ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/deployments/{deploymentId}"
            )
            .with_bearer_token()
            .with_path_param("deploymentId", deployment_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
