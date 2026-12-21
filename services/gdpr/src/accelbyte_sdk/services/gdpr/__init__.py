# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .config import (
    AdminConfigResource,
)
from .platform_closure import (
    AdminPlatformClosureResource,
)
from .user_access_requests import (
    AdminUserAccessRequestsResource,
    UserAccessRequestsResource,
)
from .user_access_requests_s2s import (
    AdminUserAccessRequestsS2sResource,
)
from .user_deletion_requests import (
    AdminUserDeletionRequestsResource,
    UserDeletionRequestsResource,
)
from .user_deletion_requests_s2s import (
    AdminUserDeletionRequestsS2sResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GdprAdmin:
    """Admin GDPR endpoints, reached through ``gdpr.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def platform_closure(self) -> AdminPlatformClosureResource:
        return AdminPlatformClosureResource(self._sdk)

    @cached_property
    def user_access_requests(self) -> AdminUserAccessRequestsResource:
        return AdminUserAccessRequestsResource(self._sdk)

    @cached_property
    def user_access_requests_s2s(self) -> AdminUserAccessRequestsS2sResource:
        return AdminUserAccessRequestsS2sResource(self._sdk)

    @cached_property
    def user_deletion_requests(self) -> AdminUserDeletionRequestsResource:
        return AdminUserDeletionRequestsResource(self._sdk)

    @cached_property
    def user_deletion_requests_s2s(self) -> AdminUserDeletionRequestsS2sResource:
        return AdminUserDeletionRequestsS2sResource(self._sdk)


class Gdpr:
    """GDPR service. Create one with ``Gdpr(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> GdprAdmin:
        return GdprAdmin(self._sdk)

    @cached_property
    def user_access_requests(self) -> UserAccessRequestsResource:
        return UserAccessRequestsResource(self._sdk)

    @cached_property
    def user_deletion_requests(self) -> UserDeletionRequestsResource:
        return UserDeletionRequestsResource(self._sdk)


__all__ = ["Gdpr", "GdprAdmin"]
