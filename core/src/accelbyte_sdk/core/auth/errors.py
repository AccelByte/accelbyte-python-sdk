# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.


class RefreshTokenRejected(Exception):
    """Raised by a refresh function when IAM rejects the grant.

    IAM answers 400 (invalid_grant / invalid_request) or 401 (token already
    rotated out) for a refresh token that can never succeed. Retrying is
    pointless: the credential manager drops the session instead. Any other
    exception (timeouts, 5xx, 429) is treated as transient and retried.
    """
