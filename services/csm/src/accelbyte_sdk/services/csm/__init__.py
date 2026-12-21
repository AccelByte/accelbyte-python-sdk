# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .app_logs import (
    AdminAppLogsResource,
)
from .app_ui import (
    AdminAppUiResource,
)
from .apps import (
    AdminAppsResource,
)
from .config import (
    AdminConfigResource,
)
from .debug import (
    AdminDebugResource,
)
from .deployments import (
    AdminDeploymentsResource,
)
from .files import (
    AdminFilesResource,
)
from .images import (
    AdminImagesResource,
)
from .key_value import (
    AdminKeyValueResource,
)
from .nosql import (
    AdminNosqlResource,
)
from .resource_limits import (
    AdminResourceLimitsResource,
)
from .security_assessment import (
    AdminSecurityAssessmentResource,
)
from .service_messages import (
    ServiceMessagesResource,
)
from .sql import (
    AdminSqlResource,
)
from .subscriptions import (
    AdminSubscriptionsResource,
)
from .topics import (
    AdminTopicsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CsmAdmin:
    """Admin CSM endpoints, reached through ``csm.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def app_logs(self) -> AdminAppLogsResource:
        return AdminAppLogsResource(self._sdk)

    @cached_property
    def app_ui(self) -> AdminAppUiResource:
        return AdminAppUiResource(self._sdk)

    @cached_property
    def apps(self) -> AdminAppsResource:
        return AdminAppsResource(self._sdk)

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def debug(self) -> AdminDebugResource:
        return AdminDebugResource(self._sdk)

    @cached_property
    def deployments(self) -> AdminDeploymentsResource:
        return AdminDeploymentsResource(self._sdk)

    @cached_property
    def files(self) -> AdminFilesResource:
        return AdminFilesResource(self._sdk)

    @cached_property
    def images(self) -> AdminImagesResource:
        return AdminImagesResource(self._sdk)

    @cached_property
    def key_value(self) -> AdminKeyValueResource:
        return AdminKeyValueResource(self._sdk)

    @cached_property
    def nosql(self) -> AdminNosqlResource:
        return AdminNosqlResource(self._sdk)

    @cached_property
    def resource_limits(self) -> AdminResourceLimitsResource:
        return AdminResourceLimitsResource(self._sdk)

    @cached_property
    def security_assessment(self) -> AdminSecurityAssessmentResource:
        return AdminSecurityAssessmentResource(self._sdk)

    @cached_property
    def sql(self) -> AdminSqlResource:
        return AdminSqlResource(self._sdk)

    @cached_property
    def subscriptions(self) -> AdminSubscriptionsResource:
        return AdminSubscriptionsResource(self._sdk)

    @cached_property
    def topics(self) -> AdminTopicsResource:
        return AdminTopicsResource(self._sdk)


class Csm:
    """CSM service. Create one with ``Csm(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> CsmAdmin:
        return CsmAdmin(self._sdk)

    @cached_property
    def service_messages(self) -> ServiceMessagesResource:
        return ServiceMessagesResource(self._sdk)


__all__ = ["Csm", "CsmAdmin"]
