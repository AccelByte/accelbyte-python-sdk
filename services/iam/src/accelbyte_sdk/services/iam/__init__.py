# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .age_restrictions import (
    AdminAgeRestrictionsResource,
    AgeRestrictionsResource,
)
from .allow_list import (
    AdminAllowListResource,
)
from .bans import (
    AdminBansResource,
)
from .client_config import (
    AdminClientConfigResource,
)
from .clients import (
    AdminClientsResource,
)
from .config import (
    AdminConfigResource,
    ConfigResource,
)
from .countries import (
    AdminCountriesResource,
    CountriesResource,
)
from .devices import (
    AdminDevicesResource,
)
from .input_validations import (
    AdminInputValidationsResource,
    InputValidationsResource,
)
from .oauth2 import (
    AdminOauth2Resource,
    Oauth2Resource,
)
from .platform_credentials import (
    AdminPlatformCredentialsResource,
    PlatformCredentialsResource,
)
from .profile_update_strategies import (
    AdminProfileUpdateStrategiesResource,
    ProfileUpdateStrategiesResource,
)
from .role_override import (
    AdminRoleOverrideResource,
)
from .roles import (
    AdminRolesResource,
    RolesResource,
)
from .sso import (
    SsoResource,
)
from .sso_credentials import (
    AdminSsoCredentialsResource,
)
from .studio_domains import (
    AdminStudioDomainsResource,
)
from .studio_sso_domains import (
    AdminStudioSsoDomainsResource,
)
from .tags import (
    AdminTagsResource,
)
from .user_mfa import (
    AdminUserMfaResource,
    UserMfaResource,
)
from .users import (
    AdminUsersResource,
    UsersResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IamAdmin:
    """Admin IAM endpoints, reached through ``iam.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def age_restrictions(self) -> AdminAgeRestrictionsResource:
        return AdminAgeRestrictionsResource(self._sdk)

    @cached_property
    def allow_list(self) -> AdminAllowListResource:
        return AdminAllowListResource(self._sdk)

    @cached_property
    def bans(self) -> AdminBansResource:
        return AdminBansResource(self._sdk)

    @cached_property
    def client_config(self) -> AdminClientConfigResource:
        return AdminClientConfigResource(self._sdk)

    @cached_property
    def clients(self) -> AdminClientsResource:
        return AdminClientsResource(self._sdk)

    @cached_property
    def config(self) -> AdminConfigResource:
        return AdminConfigResource(self._sdk)

    @cached_property
    def countries(self) -> AdminCountriesResource:
        return AdminCountriesResource(self._sdk)

    @cached_property
    def devices(self) -> AdminDevicesResource:
        return AdminDevicesResource(self._sdk)

    @cached_property
    def input_validations(self) -> AdminInputValidationsResource:
        return AdminInputValidationsResource(self._sdk)

    @cached_property
    def oauth2(self) -> AdminOauth2Resource:
        return AdminOauth2Resource(self._sdk)

    @cached_property
    def platform_credentials(self) -> AdminPlatformCredentialsResource:
        return AdminPlatformCredentialsResource(self._sdk)

    @cached_property
    def profile_update_strategies(self) -> AdminProfileUpdateStrategiesResource:
        return AdminProfileUpdateStrategiesResource(self._sdk)

    @cached_property
    def role_override(self) -> AdminRoleOverrideResource:
        return AdminRoleOverrideResource(self._sdk)

    @cached_property
    def roles(self) -> AdminRolesResource:
        return AdminRolesResource(self._sdk)

    @cached_property
    def sso_credentials(self) -> AdminSsoCredentialsResource:
        return AdminSsoCredentialsResource(self._sdk)

    @cached_property
    def studio_domains(self) -> AdminStudioDomainsResource:
        return AdminStudioDomainsResource(self._sdk)

    @cached_property
    def studio_sso_domains(self) -> AdminStudioSsoDomainsResource:
        return AdminStudioSsoDomainsResource(self._sdk)

    @cached_property
    def tags(self) -> AdminTagsResource:
        return AdminTagsResource(self._sdk)

    @cached_property
    def user_mfa(self) -> AdminUserMfaResource:
        return AdminUserMfaResource(self._sdk)

    @cached_property
    def users(self) -> AdminUsersResource:
        return AdminUsersResource(self._sdk)


class Iam:
    """IAM service. Create one with ``Iam(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> IamAdmin:
        return IamAdmin(self._sdk)

    @cached_property
    def age_restrictions(self) -> AgeRestrictionsResource:
        return AgeRestrictionsResource(self._sdk)

    @cached_property
    def config(self) -> ConfigResource:
        return ConfigResource(self._sdk)

    @cached_property
    def countries(self) -> CountriesResource:
        return CountriesResource(self._sdk)

    @cached_property
    def input_validations(self) -> InputValidationsResource:
        return InputValidationsResource(self._sdk)

    @cached_property
    def oauth2(self) -> Oauth2Resource:
        return Oauth2Resource(self._sdk)

    @cached_property
    def platform_credentials(self) -> PlatformCredentialsResource:
        return PlatformCredentialsResource(self._sdk)

    @cached_property
    def profile_update_strategies(self) -> ProfileUpdateStrategiesResource:
        return ProfileUpdateStrategiesResource(self._sdk)

    @cached_property
    def roles(self) -> RolesResource:
        return RolesResource(self._sdk)

    @cached_property
    def sso(self) -> SsoResource:
        return SsoResource(self._sdk)

    @cached_property
    def user_mfa(self) -> UserMfaResource:
        return UserMfaResource(self._sdk)

    @cached_property
    def users(self) -> UsersResource:
        return UsersResource(self._sdk)


__all__ = ["Iam", "IamAdmin"]
