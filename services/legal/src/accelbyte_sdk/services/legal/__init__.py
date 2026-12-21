# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .agreements import (
    AdminAgreementsResource,
    AgreementsResource,
)
from .base_policies import (
    AdminBasePoliciesResource,
)
from .eligibilities import (
    AdminEligibilitiesResource,
    EligibilitiesResource,
)
from .localized_versions import (
    AdminLocalizedVersionsResource,
    LocalizedVersionsResource,
)
from .policies import (
    AdminPoliciesResource,
    PoliciesResource,
)
from .utility import (
    UtilityResource,
)
from .versions import (
    AdminVersionsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LegalAdmin:
    """Admin LEGAL endpoints, reached through ``legal.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def agreements(self) -> AdminAgreementsResource:
        return AdminAgreementsResource(self._sdk)

    @cached_property
    def base_policies(self) -> AdminBasePoliciesResource:
        return AdminBasePoliciesResource(self._sdk)

    @cached_property
    def eligibilities(self) -> AdminEligibilitiesResource:
        return AdminEligibilitiesResource(self._sdk)

    @cached_property
    def localized_versions(self) -> AdminLocalizedVersionsResource:
        return AdminLocalizedVersionsResource(self._sdk)

    @cached_property
    def policies(self) -> AdminPoliciesResource:
        return AdminPoliciesResource(self._sdk)

    @cached_property
    def versions(self) -> AdminVersionsResource:
        return AdminVersionsResource(self._sdk)


class Legal:
    """LEGAL service. Create one with ``Legal(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> LegalAdmin:
        return LegalAdmin(self._sdk)

    @cached_property
    def agreements(self) -> AgreementsResource:
        return AgreementsResource(self._sdk)

    @cached_property
    def eligibilities(self) -> EligibilitiesResource:
        return EligibilitiesResource(self._sdk)

    @cached_property
    def localized_versions(self) -> LocalizedVersionsResource:
        return LocalizedVersionsResource(self._sdk)

    @cached_property
    def policies(self) -> PoliciesResource:
        return PoliciesResource(self._sdk)

    @cached_property
    def utility(self) -> UtilityResource:
        return UtilityResource(self._sdk)


__all__ = ["Legal", "LegalAdmin"]
