# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .config import (
    AdminConfigResource,
)
from .files import (
    AdminFilesResource,
    FilesResource,
)
from .locale import (
    AdminLocaleResource,
    LocaleResource,
)
from .namespaces import (
    AdminNamespacesResource,
    NamespacesResource,
)
from .profiles import (
    AdminProfilesResource,
    ProfilesResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class BasicAdmin:
    """Admin BASIC endpoints, reached through ``basic.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def files(self) -> AdminFilesResource:
        return AdminFilesResource(self._sdk)

    @cached_property
    def locale(self) -> AdminLocaleResource:
        return AdminLocaleResource(self._sdk)

    @cached_property
    def namespaces(self) -> AdminNamespacesResource:
        return AdminNamespacesResource(self._sdk)

    @cached_property
    def profiles(self) -> AdminProfilesResource:
        return AdminProfilesResource(self._sdk)


class Basic:
    """BASIC service. Create one with ``Basic(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> BasicAdmin:
        return BasicAdmin(self._sdk)

    @cached_property
    def files(self) -> FilesResource:
        return FilesResource(self._sdk)

    @cached_property
    def locale(self) -> LocaleResource:
        return LocaleResource(self._sdk)

    @cached_property
    def namespaces(self) -> NamespacesResource:
        return NamespacesResource(self._sdk)

    @cached_property
    def profiles(self) -> ProfilesResource:
        return ProfilesResource(self._sdk)


__all__ = ["Basic", "BasicAdmin"]
