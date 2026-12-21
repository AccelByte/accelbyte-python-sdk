# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from datetime import datetime, timedelta, timezone

from accelbyte_sdk.core.types.token_data import TokenBan
from accelbyte_sdk.services.iam.models import (
    AccountcommonJWTBan,
    OauthmodelTokenResponse,
    OauthmodelTokenWithDeviceCookieResponse,
)
from accelbyte_sdk.wrappers.iam import _token_mapper as mapper


def test_from_grant_maps_all_fields():
    ban = AccountcommonJWTBan(
        ban="CHAT_BAN", enabled=True, end_date="2030-01-02T03:04:05Z", targeted_namespace="ns"
    )
    t = OauthmodelTokenWithDeviceCookieResponse(
        access_token="at",
        refresh_token="rt",
        expires_in=1200,
        refresh_expires_in=86400,
        token_type="Bearer",
        user_id="user-1",
        namespace="ns",
        bans=[ban, None],
        permissions=[],
        scope="",
    )

    before = datetime.now(timezone.utc)
    td = mapper.from_grant(t)

    assert td.access_token == "at"
    assert td.refresh_token == "rt"
    assert td.expires_in == 1200
    assert td.refresh_expires_in == 86400
    assert td.user_id == "user-1"
    assert td.namespace == "ns"
    assert td.token_type == "Bearer"
    assert td.bans == [TokenBan(ban="CHAT_BAN", end_date=datetime(2030, 1, 2, 3, 4, 5, tzinfo=timezone.utc), enabled=True)]
    assert before <= td.issued_at <= datetime.now(timezone.utc) + timedelta(seconds=1)
    assert td.issued_at.tzinfo is not None


def test_from_grant_null_optional_fields_use_defaults():
    t = OauthmodelTokenWithDeviceCookieResponse.from_dict({"access_token": "at"})

    td = mapper.from_grant(t)

    assert td.expires_in == mapper.DEFAULT_EXPIRES_IN
    assert td.refresh_expires_in is None
    assert td.refresh_token is None
    assert td.token_type == ""
    assert td.bans == []


def test_from_grant_unparseable_ban_end_date_keeps_ban_without_expiry():
    t = OauthmodelTokenWithDeviceCookieResponse.from_dict(
        {"access_token": "at", "bans": [{"ban": "LOGIN_BAN", "endDate": "never"}, {"endDate": "x"}]}
    )

    td = mapper.from_grant(t)

    assert td.bans == [TokenBan(ban="LOGIN_BAN", end_date=None, enabled=True)]


def test_from_platform_maps_all_fields():
    t = OauthmodelTokenResponse.from_dict(
        {"access_token": "pat", "refresh_token": "prt", "expires_in": 600, "user_id": "user-2", "token_type": "Bearer"}
    )

    td = mapper.from_platform(t)

    assert td.access_token == "pat"
    assert td.token_type == "Bearer"
    assert td.refresh_token == "prt"
    assert td.expires_in == 600
    assert td.user_id == "user-2"
    assert td.bans == []


def test_ban_keeps_the_enabled_flag_and_defaults_to_enabled():
    t = OauthmodelTokenResponse.from_dict(
        {
            "access_token": "at",
            "expires_in": 60,
            "bans": [{"ban": "OLD", "enabled": False, "endDate": "2020-05-06T07:08:09Z"}, {"ban": "NEW"}],
        }
    )

    td = mapper.from_platform(t)

    assert td.bans == [
        TokenBan(ban="OLD", end_date=datetime(2020, 5, 6, 7, 8, 9, tzinfo=timezone.utc), enabled=False),
        TokenBan(ban="NEW", end_date=None, enabled=True),
    ]
