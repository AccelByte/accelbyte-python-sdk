# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .config import (
    AdminConfigResource,
)
from .extensions import (
    AdminExtensionsResource,
)
from .reasons import (
    AdminReasonsResource,
    ReasonsResource,
)
from .reports import (
    AdminReportsResource,
    ReportsResource,
)
from .rules import (
    AdminRulesResource,
)
from .tickets import (
    AdminTicketsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ReportingAdmin:
    """Admin REPORTING endpoints, reached through ``reporting.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def extensions(self) -> AdminExtensionsResource:
        return AdminExtensionsResource(self._sdk)

    @cached_property
    def reasons(self) -> AdminReasonsResource:
        return AdminReasonsResource(self._sdk)

    @cached_property
    def reports(self) -> AdminReportsResource:
        return AdminReportsResource(self._sdk)

    @cached_property
    def rules(self) -> AdminRulesResource:
        return AdminRulesResource(self._sdk)

    @cached_property
    def tickets(self) -> AdminTicketsResource:
        return AdminTicketsResource(self._sdk)


class Reporting:
    """REPORTING service. Create one with ``Reporting(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> ReportingAdmin:
        return ReportingAdmin(self._sdk)

    @cached_property
    def reasons(self) -> ReasonsResource:
        return ReasonsResource(self._sdk)

    @cached_property
    def reports(self) -> ReportsResource:
        return ReportsResource(self._sdk)


__all__ = ["Reporting", "ReportingAdmin"]
