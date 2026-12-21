# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Test-only RS256 signing with fixed 1024-bit keys (pure Python, no crypto dependency)."""

import base64
import hashlib
import json
import time

_DIGEST_INFO = bytes.fromhex("3031300d060960864801650304020105000420")

KEYS = {
    "kid-1": (
        0xa3aebd5eaa60524887ef0120c94e5f53b6bcc3c327bb0a9b2dd408fe58133a178f69d156b664f6d0bb540239acb35be863eaa9d7cc5da0273263940855f7bf4025722ba99ab801b9d42e31efce504a220e9bddea98d498d04870c687b9d30a4a01b2c78e317bf7e29bf5b81b85941f77aa68d7990b25e6b97d33b31e55d04b09,
        0x4ec356fca69f92f8b3f09e6a58740e0b0a73eaff8daec37bc8a1af72348f8bf4aa5e110dd8d6dcadb476c85b586f365aad39ce60b946943a48550276c06766ef8212dcb0540f884e7be08e3c20332660fed9fb69f1a9656488eb205f951fdd3b43d1e8e1322908d162ed4c9c31e2d2bb06e60425117d61e2097baf47b2ef681,
    ),
    "kid-2": (
        0xaf2e8ca9405fbf20b07f5ac3e18db09211a70c700c77902c4cb883a6c1b5988189f09eba7e880a9c1ab025048fcd4b23f53bec8d676d7bac771e5f13b3422a228c19fe0b8724073a6acba9b896cdbc69b5f13cb4db57f8bbb6e79eb25ac1f87307275723d504b470b0ef5ba6cd757ec3683e39967d61f4e4e831c1f4f44311bd,
        0xa2ac0e3048b7e06a819af174fde92df2a5f3c247f63bbca47665ccd2b8046266bfe9b1eba9fdb824775fe430153ce4aeb255fff6daf93ea3cb4567b28a7e4152a3771d1cbb369785c69b73ae8ef28d00facd8d9a93b94cda1904dce147c27cacfa815154e8043d228f89869bfdc7ddac5be0ac8ed6b3cb18cbcf9a6d21f3aca1,
    ),
}
E = 65537


def b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _int_b64(value: int) -> str:
    return b64(value.to_bytes((value.bit_length() + 7) // 8, "big"))


def jwk(kid: str, **overrides) -> dict:
    """JWKS entry as IAM serves it: no ``alg``."""
    n, _ = KEYS[kid]
    entry = {"kty": "RSA", "use": "sig", "kid": kid, "n": _int_b64(n), "e": _int_b64(E)}
    entry.update(overrides)
    return {k: v for k, v in entry.items() if v is not None}


def make_jwt(kid: str = "kid-1", claims: dict | None = None, header: dict | None = None,
             sign_with: str | None = None, now: float | None = None) -> str:
    now = time.time() if now is None else now
    claims = {"exp": now + 3600, "iat": now, "sub": "user-1"} if claims is None else claims
    header = {"alg": "RS256", "typ": "JWT", "kid": kid} if header is None else header
    signing_input = f"{b64(json.dumps(header).encode())}.{b64(json.dumps(claims).encode())}"
    n, d = KEYS[sign_with or kid]
    k = (n.bit_length() + 7) // 8
    digest_info = _DIGEST_INFO + hashlib.sha256(signing_input.encode()).digest()
    em = b"\x00\x01" + b"\xff" * (k - len(digest_info) - 3) + b"\x00" + digest_info
    sig = pow(int.from_bytes(em, "big"), d, n).to_bytes(k, "big")
    return f"{signing_input}.{b64(sig)}"
