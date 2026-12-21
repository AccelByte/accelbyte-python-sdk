# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .account import (
    AdminAccountResource,
    AccountResource,
)
from .artifacts import (
    AdminArtifactsResource,
)
from .dedicated_servers import (
    AdminDedicatedServersResource,
    DedicatedServersResource,
)
from .dev_server_config import (
    AdminDevServerConfigResource,
)
from .fleet_commander import (
    FleetCommanderResource,
)
from .fleets import (
    AdminFleetsResource,
)
from .images import (
    AdminImagesResource,
)
from .info import (
    AdminInfoResource,
    InfoResource,
)
from .qos import (
    AdminQosResource,
)
from .watchdogs import (
    WatchdogsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AmsAdmin:
    """Admin AMS endpoints, reached through ``ams.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def account(self) -> AdminAccountResource:
        return AdminAccountResource(self._sdk)

    @cached_property
    def artifacts(self) -> AdminArtifactsResource:
        return AdminArtifactsResource(self._sdk)

    @cached_property
    def dedicated_servers(self) -> AdminDedicatedServersResource:
        return AdminDedicatedServersResource(self._sdk)

    @cached_property
    def dev_server_config(self) -> AdminDevServerConfigResource:
        return AdminDevServerConfigResource(self._sdk)

    @cached_property
    def fleets(self) -> AdminFleetsResource:
        return AdminFleetsResource(self._sdk)

    @cached_property
    def images(self) -> AdminImagesResource:
        return AdminImagesResource(self._sdk)

    @cached_property
    def info(self) -> AdminInfoResource:
        return AdminInfoResource(self._sdk)

    @cached_property
    def qos(self) -> AdminQosResource:
        return AdminQosResource(self._sdk)


class Ams:
    """AMS service. Create one with ``Ams(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> AmsAdmin:
        return AmsAdmin(self._sdk)

    @cached_property
    def account(self) -> AccountResource:
        return AccountResource(self._sdk)

    @cached_property
    def dedicated_servers(self) -> DedicatedServersResource:
        return DedicatedServersResource(self._sdk)

    @cached_property
    def fleet_commander(self) -> FleetCommanderResource:
        return FleetCommanderResource(self._sdk)

    @cached_property
    def info(self) -> InfoResource:
        return InfoResource(self._sdk)

    @cached_property
    def watchdogs(self) -> WatchdogsResource:
        return WatchdogsResource(self._sdk)


__all__ = ["Ams", "AmsAdmin"]
