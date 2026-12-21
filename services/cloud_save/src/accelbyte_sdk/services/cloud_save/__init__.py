# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .game_files import (
    AdminGameFilesResource,
    GameFilesResource,
)
from .game_records import (
    AdminGameRecordsResource,
    GameRecordsResource,
)
from .game_records_protected import (
    AdminGameRecordsProtectedResource,
)
from .plugin_config import (
    AdminPluginConfigResource,
)
from .tags import (
    AdminTagsResource,
    TagsResource,
)
from .user_files import (
    AdminUserFilesResource,
    UserFilesResource,
)
from .user_records import (
    AdminUserRecordsResource,
    UserRecordsResource,
)
from .user_records_protected import (
    AdminUserRecordsProtectedResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class CloudSaveAdmin:
    """Admin CLOUD SAVE endpoints, reached through ``cloud_save.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def game_files(self) -> AdminGameFilesResource:
        return AdminGameFilesResource(self._sdk)

    @cached_property
    def game_records(self) -> AdminGameRecordsResource:
        return AdminGameRecordsResource(self._sdk)

    @cached_property
    def game_records_protected(self) -> AdminGameRecordsProtectedResource:
        return AdminGameRecordsProtectedResource(self._sdk)

    @cached_property
    def plugin_config(self) -> AdminPluginConfigResource:
        return AdminPluginConfigResource(self._sdk)

    @cached_property
    def tags(self) -> AdminTagsResource:
        return AdminTagsResource(self._sdk)

    @cached_property
    def user_files(self) -> AdminUserFilesResource:
        return AdminUserFilesResource(self._sdk)

    @cached_property
    def user_records(self) -> AdminUserRecordsResource:
        return AdminUserRecordsResource(self._sdk)

    @cached_property
    def user_records_protected(self) -> AdminUserRecordsProtectedResource:
        return AdminUserRecordsProtectedResource(self._sdk)


class CloudSave:
    """CLOUD SAVE service. Create one with ``CloudSave(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> CloudSaveAdmin:
        return CloudSaveAdmin(self._sdk)

    @cached_property
    def game_files(self) -> GameFilesResource:
        return GameFilesResource(self._sdk)

    @cached_property
    def game_records(self) -> GameRecordsResource:
        return GameRecordsResource(self._sdk)

    @cached_property
    def tags(self) -> TagsResource:
        return TagsResource(self._sdk)

    @cached_property
    def user_files(self) -> UserFilesResource:
        return UserFilesResource(self._sdk)

    @cached_property
    def user_records(self) -> UserRecordsResource:
        return UserRecordsResource(self._sdk)


__all__ = ["CloudSave", "CloudSaveAdmin"]
