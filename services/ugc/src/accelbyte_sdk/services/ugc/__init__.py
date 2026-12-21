# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .channels import (
    AdminChannelsResource,
    ChannelsResource,
)
from .config import (
    AdminConfigResource,
)
from .content import (
    AdminContentResource,
    ContentResource,
)
from .creators import (
    CreatorsResource,
)
from .engagements import (
    EngagementsResource,
)
from .groups import (
    AdminGroupsResource,
    GroupsResource,
)
from .staging import (
    StagingResource,
)
from .staging_content import (
    AdminStagingContentResource,
)
from .tags import (
    AdminTagsResource,
    TagsResource,
)
from .types import (
    AdminTypesResource,
    TypesResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UgcAdmin:
    """Admin UGC endpoints, reached through ``ugc.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def channels(self) -> AdminChannelsResource:
        return AdminChannelsResource(self._sdk)

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def content(self) -> AdminContentResource:
        return AdminContentResource(self._sdk)

    @cached_property
    def groups(self) -> AdminGroupsResource:
        return AdminGroupsResource(self._sdk)

    @cached_property
    def staging_content(self) -> AdminStagingContentResource:
        return AdminStagingContentResource(self._sdk)

    @cached_property
    def tags(self) -> AdminTagsResource:
        return AdminTagsResource(self._sdk)

    @cached_property
    def types(self) -> AdminTypesResource:
        return AdminTypesResource(self._sdk)


class Ugc:
    """UGC service. Create one with ``Ugc(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> UgcAdmin:
        return UgcAdmin(self._sdk)

    @cached_property
    def channels(self) -> ChannelsResource:
        return ChannelsResource(self._sdk)

    @cached_property
    def content(self) -> ContentResource:
        return ContentResource(self._sdk)

    @cached_property
    def creators(self) -> CreatorsResource:
        return CreatorsResource(self._sdk)

    @cached_property
    def engagements(self) -> EngagementsResource:
        return EngagementsResource(self._sdk)

    @cached_property
    def groups(self) -> GroupsResource:
        return GroupsResource(self._sdk)

    @cached_property
    def staging(self) -> StagingResource:
        return StagingResource(self._sdk)

    @cached_property
    def tags(self) -> TagsResource:
        return TagsResource(self._sdk)

    @cached_property
    def types(self) -> TypesResource:
        return TypesResource(self._sdk)


__all__ = ["Ugc", "UgcAdmin"]
