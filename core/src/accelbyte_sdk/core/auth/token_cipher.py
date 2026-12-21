# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""The cross-language refresh-token cipher (Swappable Interfaces section 11, Porting Guide section 21).

``encoded[i] = plaintext[i] XOR key[i mod len(key)]`` with ``key`` the UTF-8 bytes of the device id, then
Base64. Symmetric and obfuscation only: it lets every SDK port read a refresh token stored on the same
device, it is not security.
"""

from __future__ import annotations

import base64
import binascii


def _xor(data: bytes, key: bytes) -> bytes:
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def encode_refresh_token(plaintext: str | None, device_id: str | None) -> str:
    """Cipher text of ``plaintext``; "" for an empty token or a missing key."""
    if not plaintext or not device_id:
        return ""
    return base64.b64encode(_xor(plaintext.encode("utf-8"), device_id.encode("utf-8"))).decode("ascii")


def decode_refresh_token(encoded: str | None, device_id: str | None) -> str | None:
    """Reverses ``encode_refresh_token``. "" for an empty input; None for invalid Base64 or a missing key,
    so the caller falls back to a fresh login."""
    if not encoded:
        return ""
    if not device_id:
        return None
    try:
        raw = base64.b64decode(encoded.encode("ascii"), validate=True)
    except (binascii.Error, ValueError, UnicodeEncodeError):
        return None
    try:
        return _xor(raw, device_id.encode("utf-8")).decode("utf-8")
    except UnicodeDecodeError:
        return None
