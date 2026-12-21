# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Converts generated IAM token models into core ``TokenData``."""

from __future__ import annotations

from datetime import datetime, timezone

from accelbyte_sdk.core.types.token_data import TokenBan, TokenData
from accelbyte_sdk.services.iam.models import (
    AccountcommonJWTBan,
    OauthmodelTokenResponse,
    OauthmodelTokenWithDeviceCookieResponse,
)

# Used when IAM omits expires_in.
DEFAULT_EXPIRES_IN = 3600


def from_grant(t: OauthmodelTokenWithDeviceCookieResponse) -> TokenData:
    """Convert a ``grant_token`` response into ``TokenData``; ``expires_in`` defaults to ``DEFAULT_EXPIRES_IN`` when absent."""
    return _of(t)


def from_platform(t: OauthmodelTokenResponse) -> TokenData:
    """Convert a platform-style token response into ``TokenData``; ``expires_in`` defaults to ``DEFAULT_EXPIRES_IN`` when absent."""
    return _of(t)


def _of(t: OauthmodelTokenWithDeviceCookieResponse | OauthmodelTokenResponse) -> TokenData:
    return TokenData(
        access_token=t.access_token,
        refresh_token=t.refresh_token,
        expires_in=t.expires_in if t.expires_in is not None else DEFAULT_EXPIRES_IN,
        refresh_expires_in=t.refresh_expires_in,
        user_id=t.user_id,
        namespace=t.namespace,
        issued_at=datetime.now(timezone.utc),
        bans=_bans(t.bans),
        token_type=t.token_type or "",
    )


def _bans(bans: list[AccountcommonJWTBan] | None) -> list[TokenBan]:
    return [
        TokenBan(ban=b.ban, end_date=_parse_date(b.end_date), enabled=b.enabled is None or b.enabled)
        for b in bans or []
        if b is not None and b.ban is not None
    ]


def _parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        # fromisoformat accepts a trailing "Z" only from Python 3.11.
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
