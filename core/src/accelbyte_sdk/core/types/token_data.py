# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class TokenBan:
    ban: str
    end_date: datetime | None = None  # None = permanent
    enabled: bool = True


@dataclass
class TokenData:
    access_token: str
    expires_in: int
    issued_at: datetime
    refresh_token: str | None = None
    refresh_expires_in: int | None = None
    user_id: str | None = None
    namespace: str | None = None
    bans: list[TokenBan] = field(default_factory=list)
    # Appended with a default so existing positional callers keep working. IAM sends "Bearer".
    token_type: str = ""


@dataclass
class StoredTokenData:
    """What a durable ``TokenStorage`` keeps: the refresh token as XOR + Base64 cipher text (keyed by the
    device id, see ``auth.token_cipher``) and its absolute expiry, checked before decoding."""

    encoded_refresh_token: str
    expires_at: datetime
