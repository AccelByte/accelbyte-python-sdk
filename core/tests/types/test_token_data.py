# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from datetime import datetime, timezone
from accelbyte_sdk.core.types import TokenData, TokenBan, StoredTokenData


def test_token_data_minimal():
    now = datetime.now(timezone.utc)
    token = TokenData(access_token="abc", expires_in=3600, issued_at=now)
    assert token.refresh_token is None
    assert token.bans == []


def test_token_type_defaults_to_empty_and_keeps_positional_order():
    now = datetime.now(timezone.utc)
    assert TokenData(access_token="abc", expires_in=3600, issued_at=now).token_type == ""
    # Positional callers of the original field order still bind correctly.
    token = TokenData("abc", 3600, now, "rt", 7200, "u1", "ns", [], "Bearer")
    assert (token.refresh_token, token.user_id, token.token_type) == ("rt", "u1", "Bearer")


def test_token_data_with_bans():
    now = datetime.now(timezone.utc)
    ban = TokenBan(ban="CHAT")
    token = TokenData(access_token="abc", expires_in=3600, issued_at=now, bans=[ban])
    assert token.bans[0].ban == "CHAT"


def test_stored_token_data():
    now = datetime.now(timezone.utc)
    stored = StoredTokenData(encoded_refresh_token="mytoken", expires_at=now)
    assert stored.encoded_refresh_token == "mytoken"
