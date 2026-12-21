# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .passes import (
    AdminPassesResource,
)
from .progress import (
    AdminProgressResource,
    ProgressResource,
)
from .rewards import (
    AdminRewardsResource,
)
from .seasons import (
    AdminSeasonsResource,
    SeasonsResource,
)
from .tiers import (
    AdminTiersResource,
)
from .utilities import (
    AdminUtilitiesResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SeasonPassAdmin:
    """Admin SEASON PASS endpoints, reached through ``season_pass.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def passes(self) -> AdminPassesResource:
        return AdminPassesResource(self._sdk)

    @cached_property
    def progress(self) -> AdminProgressResource:
        return AdminProgressResource(self._sdk)

    @cached_property
    def rewards(self) -> AdminRewardsResource:
        return AdminRewardsResource(self._sdk)

    @cached_property
    def seasons(self) -> AdminSeasonsResource:
        return AdminSeasonsResource(self._sdk)

    @cached_property
    def tiers(self) -> AdminTiersResource:
        return AdminTiersResource(self._sdk)

    @cached_property
    def utilities(self) -> AdminUtilitiesResource:
        return AdminUtilitiesResource(self._sdk)


class SeasonPass:
    """SEASON PASS service. Create one with ``SeasonPass(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> SeasonPassAdmin:
        return SeasonPassAdmin(self._sdk)

    @cached_property
    def progress(self) -> ProgressResource:
        return ProgressResource(self._sdk)

    @cached_property
    def seasons(self) -> SeasonsResource:
        return SeasonsResource(self._sdk)


__all__ = ["SeasonPass", "SeasonPassAdmin"]
