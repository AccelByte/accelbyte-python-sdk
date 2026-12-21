# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .group_definitions import (
    AdminGroupDefinitionsResource,
)
from .groups import (
    AdminGroupsResource,
    GroupsResource,
)
from .membership import (
    AdminMembershipResource,
    MembershipResource,
)
from .requests import (
    RequestsResource,
)
from .roles import (
    AdminRolesResource,
    RolesResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GroupAdmin:
    """Admin GROUP endpoints, reached through ``group.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def group_definitions(self) -> AdminGroupDefinitionsResource:
        return AdminGroupDefinitionsResource(self._sdk)

    @cached_property
    def groups(self) -> AdminGroupsResource:
        return AdminGroupsResource(self._sdk)

    @cached_property
    def membership(self) -> AdminMembershipResource:
        return AdminMembershipResource(self._sdk)

    @cached_property
    def roles(self) -> AdminRolesResource:
        return AdminRolesResource(self._sdk)


class Group:
    """GROUP service. Create one with ``Group(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> GroupAdmin:
        return GroupAdmin(self._sdk)

    @cached_property
    def groups(self) -> GroupsResource:
        return GroupsResource(self._sdk)

    @cached_property
    def membership(self) -> MembershipResource:
        return MembershipResource(self._sdk)

    @cached_property
    def requests(self) -> RequestsResource:
        return RequestsResource(self._sdk)

    @cached_property
    def roles(self) -> RolesResource:
        return RolesResource(self._sdk)


__all__ = ["Group", "GroupAdmin"]
