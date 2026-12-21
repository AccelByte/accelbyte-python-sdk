# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelAppItem,
    ApimodelApplyAppConfigV5Request,
    ApimodelAppResourceRecommendationV5Response,
    ApimodelCreateAppV5Request,
    ApimodelGetAppStatusProgressResponse,
    ApimodelIncreaseLimitFormV5Request,
    ApimodelListAppsV5Request,
    ApimodelListAppsV5Response,
    ApimodelUpdateAppResourcesV5Request,
    ApimodelUpdateAppV5Request,
    GeneratedGetAppReleaseV1Response,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminAppsResource:
    """Admin apps endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_release_info(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[GeneratedGetAppReleaseV1Response]:
        """Gets the Latest Release Version info of this App

        Required permission : `ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]`

        Gets the Latest Release Version info of this App

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/apps/{app}/release"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GeneratedGetAppReleaseV1Response.from_dict)

    async def get_status_progress_v4(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelGetAppStatusProgressResponse]:
        """Get in-progress long-running operation steps for the extend app (stepper)

        Returns step rows for the current or last tracked operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]

        Args:
            app: App Name
            namespace: Game namespace
        """
        warnings.warn(
            "get_status_progress_v4 is deprecated: use get_status_progress() instead. This is API v4, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/status-progress"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetAppStatusProgressResponse.from_dict)

    async def list(
        self,
        *,
        body: ApimodelListAppsV5Request | dict[str, Any],
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelListAppsV5Response]:
        """Get list of extend apps on a given game namespace (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Available scenario:
        - scenario 1: &lt;code&gt;function-override&lt;/code&gt;
        - scenario 2: &lt;code&gt;service-extension&lt;/code&gt;
        - scenario 3: &lt;code&gt;event-handler&lt;/code&gt;


        Available app status:
        - &lt;code&gt;app-creating&lt;/code&gt;
        - &lt;code&gt;app-creation-failed&lt;/code&gt;
        - &lt;code&gt;app-creation-timeout&lt;/code&gt;
        - &lt;code&gt;app-undeployed&lt;/code&gt;
        - &lt;code&gt;deployment-in-progress&lt;/code&gt;
        - &lt;code&gt;deployment-failed&lt;/code&gt;
        - &lt;code&gt;deployment-timeout&lt;/code&gt;
        - &lt;code&gt;deployment-running&lt;/code&gt;
        - &lt;code&gt;deployment-down&lt;/code&gt;
        - &lt;code&gt;app-stopping&lt;/code&gt;
        - &lt;code&gt;app-stop-failed&lt;/code&gt;
        - &lt;code&gt;app-stop-timeout&lt;/code&gt;
        - &lt;code&gt;app-stopped&lt;/code&gt;
        - &lt;code&gt;app-removing&lt;/code&gt;
        - &lt;code&gt;app-removed&lt;/code&gt;
        - &lt;code&gt;app-remove-timeout&lt;/code&gt;


        Put empty object {} for no filter

        Args:
            namespace: Game namespace
            limit: Limit
            offset: Offset
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps"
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
        return parse(response.ok, ApimodelListAppsV5Response.from_dict)

    async def get(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelAppItem]:
        """Get extend app by name (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Get extend app by name

        Available scenario:
        - scenario 3: &lt;code&gt;event-handler&lt;/code&gt;
        - scenario 1: &lt;code&gt;function-override&lt;/code&gt;
        - scenario 2: &lt;code&gt;service-extension&lt;/code&gt;


        Available app status:
        - &lt;code&gt;app-creating&lt;/code&gt;
        - &lt;code&gt;app-creation-failed&lt;/code&gt;
        - &lt;code&gt;app-creation-timeout&lt;/code&gt;
        - &lt;code&gt;app-undeployed&lt;/code&gt;
        - &lt;code&gt;deployment-in-progress&lt;/code&gt;
        - &lt;code&gt;deployment-failed&lt;/code&gt;
        - &lt;code&gt;deployment-timeout&lt;/code&gt;
        - &lt;code&gt;deployment-running&lt;/code&gt;
        - &lt;code&gt;deployment-down&lt;/code&gt;
        - &lt;code&gt;app-stopping&lt;/code&gt;
        - &lt;code&gt;app-stop-failed&lt;/code&gt;
        - &lt;code&gt;app-stop-timeout&lt;/code&gt;
        - &lt;code&gt;app-stopped&lt;/code&gt;
        - &lt;code&gt;app-removing&lt;/code&gt;
        - &lt;code&gt;app-removed&lt;/code&gt;
        - &lt;code&gt;app-remove-timeout&lt;/code&gt;

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppItem.from_dict)

    async def create(
        self,
        *,
        app: str,
        body: ApimodelCreateAppV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelAppItem]:
        """Create new extend app (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [CREATE]&lt;/code&gt;

        Create new extend app with name provided by {app} path parameter and specified scenario type

        Available scenario:
        - scenario 1: &lt;code&gt;function-override&lt;/code&gt;
        - scenario 2: &lt;code&gt;service-extension&lt;/code&gt;
        - scenario 3: &lt;code&gt;event-handler&lt;/code&gt;


        Available app status:
        - &lt;code&gt;app-creating&lt;/code&gt;
        - &lt;code&gt;app-creation-failed&lt;/code&gt;
        - &lt;code&gt;app-creation-timeout&lt;/code&gt;
        - &lt;code&gt;app-undeployed&lt;/code&gt;
        - &lt;code&gt;deployment-in-progress&lt;/code&gt;
        - &lt;code&gt;deployment-failed&lt;/code&gt;
        - &lt;code&gt;deployment-timeout&lt;/code&gt;
        - &lt;code&gt;deployment-running&lt;/code&gt;
        - &lt;code&gt;deployment-down&lt;/code&gt;
        - &lt;code&gt;app-stopping&lt;/code&gt;
        - &lt;code&gt;app-stop-failed&lt;/code&gt;
        - &lt;code&gt;app-stop-timeout&lt;/code&gt;
        - &lt;code&gt;app-stopped&lt;/code&gt;
        - &lt;code&gt;app-removing&lt;/code&gt;
        - &lt;code&gt;app-removed&lt;/code&gt;
        - &lt;code&gt;app-remove-timeout&lt;/code&gt;

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppItem.from_dict)

    async def delete(
        self,
        *,
        app: str,
        forced: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Delete an extend app and all of its resources (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [DELETE]&lt;/code&gt;

        Removes the app&#39;s deployments, helm releases, stored manifests,
        secrets, ECR repository, configuration (DB + SSM), and — when the
        last app of a game namespace or studio is removed — the namespace
        and provisioner infrastructure. The cascade runs asynchronously;
        the app row transitions app-removing and is deleted on completion
        (app-remove-timeout after 1 hour).

        Args:
            app: App Name
            namespace: Game namespace
            forced: Force deletion (true|false) — bypasses the status guard only
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if forced is not None:
            builder = builder.with_query_param("forced", forced)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        app: str,
        body: ApimodelUpdateAppV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelAppItem]:
        """Update extend app (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [UPDATE]&lt;/code&gt;

        Updates the app description. The enableDebugMode field is accepted
        for compatibility but ignored — use the debug-mode endpoint instead.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppItem.from_dict)

    async def apply(
        self,
        *,
        app: str,
        body: ApimodelApplyAppConfigV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelAppItem]:
        """Declaratively create or update an extend app from a spec (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP []&lt;/code&gt;

        Idempotent endpoint that creates or updates an Extend app from a declarative spec.
        Uses three-way merge semantics (kubectl apply) for variables, secrets, and permissions.

        Note: preferred_k8s_namespace is only used on the initial create call; it is ignored on subsequent apply calls.
        On the first apply after creation the deletion phase is skipped (no prior apply state recorded).

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/apply"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppItem.from_dict)

    async def update_resource(
        self,
        *,
        app: str,
        body: ApimodelUpdateAppResourcesV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelAppItem]:
        """Update extend app resources (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [UPDATE]&lt;/code&gt;

        Updates the app&#39;s requested cpu/memory/replica/autoscaling values
        and VM sharing configuration. When the app is currently running, a
        redeploy is triggered automatically to apply the new values.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/resources"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppItem.from_dict)

    async def request_resource_limit_increase(
        self,
        *,
        app: str,
        body: ApimodelIncreaseLimitFormV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Request an extend app replica-limit increase (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [UPDATE]&lt;/code&gt;

        Sends an email to the ops team with the app details and requested
        replica limit. Response is 204 No Content on success; the request
        is best-effort — no DB record is created.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/resources/form"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_resource_recommendation(
        self,
        *,
        app: str,
        target_hpa_cpu_pct: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelAppResourceRecommendationV5Response]:
        """Get a CPU/memory sizing recommendation for an extend app (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Returns a deterministic, Prometheus/Mimir-backed CPU/memory sizing
        recommendation: current values, observed usage, the recommendation
        itself, confidence/reasoning/warnings, and a single-app cost
        impact estimate. Sparse or unmatched usage data never fails the
        request — it lowers Confidence to Low and adds a warning instead.

        Args:
            app: App Name
            namespace: Game namespace
            target_hpa_cpu_pct: Override the app's deployed HPA target CPU utilization percent (10-500) for the CPU formula
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/resources/recommendation"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if target_hpa_cpu_pct is not None:
            builder = builder.with_query_param("target_hpa_cpu_pct", target_hpa_cpu_pct)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppResourceRecommendationV5Response.from_dict)

    async def start(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Start an extend app from its latest deployment (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [UPDATE]&lt;/code&gt;

        Re-applies the helm release of the app&#39;s latest deployment (no
        re-render — configuration changes require a redeploy) and
        transitions to deployment-in-progress; the async workflow completes
        the start (deployment-running) or times out after 1 hour. Apps in
        creating/stopping/removing states cannot be started (400).

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/start"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_status_progress(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelGetAppStatusProgressResponse]:
        """Get in-progress long-running operation steps for the extend app (stepper)

        Returns step rows for the current or last tracked operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/status-progress"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetAppStatusProgressResponse.from_dict)

    async def stop(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Stop a running extend app (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [UPDATE]&lt;/code&gt;

        Uninstalls the helm release of the app&#39;s latest deployment and
        transitions the app to app-stopping; the async workflow completes
        the stop (app-stopped) or times out after 1 hour (app-stop-timeout).
        Apps must be in deployment-running, deployment-down, or
        deployment-in-progress state (400 otherwise).

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/stop"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
