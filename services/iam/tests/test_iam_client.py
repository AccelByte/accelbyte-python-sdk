# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import inspect

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.services.iam import Iam, IamAdmin
from accelbyte_sdk.services.iam.oauth2 import Oauth2Resource
from accelbyte_sdk.services.iam.users import AdminUsersResource, UsersResource


@pytest.fixture
def sdk():
    return AccelByteSDK(
        base_url="https://demo.accelbyte.io",
        client_id="cid",
        client_secret="csec",
        namespace="ns",
    )


def test_iam_exposes_public_resources_as_attributes(sdk):
    iam = Iam(sdk)
    assert isinstance(iam.users, UsersResource)
    assert isinstance(iam.oauth2, Oauth2Resource)


def test_admin_resources_are_nested_under_admin(sdk):
    iam = Iam(sdk)
    assert isinstance(iam.admin, IamAdmin)
    assert isinstance(iam.admin.users, AdminUsersResource)
    assert not hasattr(iam, "bans")  # admin-only resource
    assert hasattr(iam.admin, "bans")


def test_resources_are_created_once_per_iam(sdk):
    iam = Iam(sdk)
    assert iam.users is iam.users
    assert iam.admin is iam.admin
    assert iam.admin.users is iam.admin.users


def test_resources_share_the_given_sdk(sdk):
    iam = Iam(sdk)
    assert iam.users._sdk is sdk
    assert iam.admin.users._sdk is sdk


def test_operation_parameters_are_keyword_only(sdk):
    iam = Iam(sdk)
    for method in (iam.admin.users.delete, iam.admin.users.list_admins, iam.oauth2.grant_token):
        params = inspect.signature(method).parameters.values()
        assert all(p.kind is inspect.Parameter.KEYWORD_ONLY for p in params)


def test_parameter_names_are_snake_case(sdk):
    params = inspect.signature(Iam(sdk).admin.users.list_admins).parameters
    assert "role_id" in params
    assert "roleId" not in params


def test_required_parameters_come_first(sdk):
    params = list(inspect.signature(Iam(sdk).oauth2.grant_token).parameters.values())
    assert params[0].name == "grant_type"
    assert params[0].default is inspect.Parameter.empty
