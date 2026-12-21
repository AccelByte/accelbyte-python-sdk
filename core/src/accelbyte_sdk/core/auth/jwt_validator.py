# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Client-side RS256 JWT validation (Porting guide section 19).

``JwksCache`` holds the IAM signing keys for the process lifetime; ``JwtValidator``
runs the nine validation steps in the exact order of the spec. RSA verification is
plain PKCS#1 v1.5 over SHA-256 using Python integers, so core needs no crypto
dependency. Token refresh never goes through this module.
"""

from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import json
import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.auth.claims import Claims, claims_from_payload
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.result import Result

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK

#: A token's ``iat`` may be at most this many seconds ahead of the local clock.
CLOCK_SKEW_SECONDS = 10

JWKS_PATH = "/iam/v3/oauth/jwks"

#: A kid longer than this is rejected without any lookup or fetch (the kid is attacker-controlled).
MAX_KID_LENGTH = 256

#: At most one kid-miss-triggered JWKS refetch per this many seconds.
KID_MISS_REFETCH_INTERVAL = 30.0

# DER prefix of DigestInfo for SHA-256 (RFC 8017 section 9.2).
_SHA256_DIGEST_INFO = bytes.fromhex("3031300d060960864801650304020105000420")


class JwtFailure(str, Enum):
    """Failure cases of the validation result type."""

    MALFORMED_JWT = "MalformedJwt"
    ALGORITHM_MISMATCH = "AlgorithmMismatch"
    SIGNATURE_MISMATCH = "SignatureMismatch"
    TOKEN_EXPIRED = "TokenExpired"
    CLOCK_SKEW_VIOLATION = "ClockSkewViolation"


@dataclass(frozen=True)
class JwkKey:
    kid: str
    n: int
    e: int


def _b64url_decode(value: str) -> bytes:
    return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))


def _b64url_decode_canonical(value: str) -> bytes:
    """Strict base64url: only the unpadded canonical spelling of the decoded bytes is accepted.

    Rejects '=' padding, '+' '/', stray characters and non-zero spare bits, so one signature
    has exactly one textual form (revocation hashes the raw token text).
    """
    if not value.isascii():
        raise ValueError("non-ascii signature")
    data = base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))
    if base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii") != value:
        raise ValueError("non-canonical base64url")
    return data


def _fail(failure: JwtFailure, detail: str = "") -> Result[dict[str, Any]]:
    message = f"{failure.value}: {detail}" if detail else failure.value
    return Result.failure(ErrorContext(ErrorKind.AUTH_ERROR, message, ags_code=failure.value))


def parse_jwk_set(keys: list[dict[str, Any]]) -> dict[str, JwkKey]:
    """Select signing keys: ``kty=RSA`` AND ``use=sig`` AND ``kid`` present. ``alg`` is ignored."""
    selected: dict[str, JwkKey] = {}
    for key in keys:
        if key.get("kty") != "RSA" or key.get("use") != "sig" or not key.get("kid"):
            continue
        try:
            n = int.from_bytes(_b64url_decode(key["n"]), "big")
            e = int.from_bytes(_b64url_decode(key["e"]), "big")
        except (KeyError, TypeError, ValueError):
            continue
        selected[key["kid"]] = JwkKey(kid=key["kid"], n=n, e=e)
    return selected


JwksFetcher = Callable[[], Awaitable[Result[list[dict[str, Any]]]]]


class JwksCache:
    """Process-lifetime JWKS cache without TTL.

    Concurrent first lookups share one fetch. A ``kid`` miss triggers a re-fetch
    (see ``JwtValidator``), at most one per ``miss_interval`` seconds (default 30) so a
    forged ``kid`` cannot make the cache hammer the JWKS endpoint; a rotated key still
    resolves within the interval. Unknown kids are not remembered, so memory does not grow
    with fabricated kids. Fetch failures are never cached.
    """

    def __init__(
        self,
        fetch: JwksFetcher,
        *,
        miss_interval: float = KID_MISS_REFETCH_INTERVAL,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._fetch = fetch
        self._keys: dict[str, JwkKey] | None = None
        self._lock = asyncio.Lock()
        self._miss_interval = miss_interval
        self._clock = clock
        self._last_miss_fetch: float | None = None
        self._inflight: "asyncio.Future[Result[None]] | None" = None

    @classmethod
    def for_sdk(
        cls, sdk: "AccelByteSDK", headers: "Callable[[], Mapping[str, str] | None] | None" = None
    ) -> "JwksCache":
        """Cache that fetches ``GET /iam/v3/oauth/jwks`` (hardcoded, section 19) without auth.

        Unauthenticated on purpose: the keys are needed to validate the very token a
        login just obtained, before any token exists to authorise the call.

        ``headers`` (optional) is called on every fetch and its result is sent as extra
        request headers (never ``Authorization``).
        """

        async def fetch() -> Result[list[dict[str, Any]]]:
            url = sdk.config.base_url().rstrip("/") + JWKS_PATH
            # without_cache: a cached (Cache-Control) JWKS must not outlive a key rotation.
            request = sdk.raw().get(url).without_cache()
            for name, value in ((headers() if headers is not None else None) or {}).items():
                if name.lower() != "authorization":
                    request = request.with_header(name, value)
            result = await request.execute()
            if result.is_err():
                return Result.failure(result.err)  # type: ignore[arg-type]
            response = result.ok
            assert response is not None
            if not 200 <= response.status_code < 300:
                return Result.failure(ErrorContext(
                    ErrorKind.SERVER_ERROR if response.status_code >= 500 else ErrorKind.CLIENT_ERROR,
                    f"JWKS fetch failed: HTTP {response.status_code}",
                ))
            try:
                return Result.success(list(json.loads(response.body).get("keys") or []))
            except (ValueError, AttributeError, TypeError) as e:
                return Result.failure(ErrorContext(ErrorKind.PARSE_ERROR, f"JWKS unparseable: {e}", cause=e))

        return cls(fetch)

    async def get(self, kid: str) -> Result[JwkKey | None]:
        """Key for ``kid`` (``None`` if the set has none), fetching on first use."""
        if len(kid) > MAX_KID_LENGTH:
            return Result.success(None)
        if self._keys is None:
            loaded = await self._load(stale=None, force=False)
            if loaded.is_err():
                return Result.failure(loaded.err)  # type: ignore[arg-type]
        return Result.success(self._keys.get(kid))  # type: ignore[union-attr]

    async def refresh(self) -> Result[None]:
        """Re-fetch the key set (used once on a ``kid`` miss)."""
        return await self._load(stale=self._keys, force=True)

    async def refresh_on_miss(self) -> Result[None]:
        """Re-fetch after a ``kid`` miss, at most once per ``miss_interval``.

        Callers that miss while a miss-triggered refetch is in flight wait for it and then
        re-read the key set (so a rotated kid resolves for all of them). Inside the interval
        with nothing in flight nothing is fetched and the caller keeps its negative answer.
        A failed refetch does not consume the interval."""
        inflight = self._inflight
        if inflight is not None:
            return await asyncio.shield(inflight)
        now = self._clock()
        if self._last_miss_fetch is not None and now - self._last_miss_fetch < self._miss_interval:
            return Result.success(None)
        task = asyncio.ensure_future(self.refresh())
        self._inflight = task

        def _settle(done: "asyncio.Future[Result[None]]") -> None:
            # Runs however the task ends, independent of the leader caller surviving.
            if self._inflight is done:
                self._inflight = None
            if done.cancelled():
                return
            if done.exception() is None and done.result().is_ok():
                self._last_miss_fetch = now

        task.add_done_callback(_settle)
        return await asyncio.shield(task)

    async def _load(self, stale: dict[str, JwkKey] | None, force: bool) -> Result[None]:
        async with self._lock:
            # Another caller may have loaded the set while this one waited for the lock.
            if self._keys is not None and (not force or self._keys is not stale):
                return Result.success(None)
            fetched = await self._fetch()
            if fetched.is_err():
                return Result.failure(fetched.err)  # type: ignore[arg-type]
            self._keys = parse_jwk_set(fetched.ok or [])
            return Result.success(None)


class JwtValidator:
    """Validates an IAM access token. ``validate`` returns the claims on success."""

    def __init__(self, jwks: JwksCache, clock: Callable[[], float] = time.time) -> None:
        self._jwks = jwks
        self._clock = clock

    async def validate_claims(self, token: str) -> Result[Claims]:
        """Verify exactly like ``validate`` and return the full payload as ``Claims``
        (permissions, namespace roles, extend_namespace, ...)."""
        verified = await self.validate(token)
        if verified.is_err():
            return Result.failure(verified.err)  # type: ignore[arg-type]
        try:
            return Result.success(claims_from_payload(verified.ok))
        except ValueError as e:
            return _fail(JwtFailure.MALFORMED_JWT, str(e))

    async def validate(self, token: str) -> Result[dict[str, Any]]:
        # 1. Format
        parts = token.split(".") if isinstance(token, str) else []
        if len(parts) != 3 or not all(parts[:2]):
            return _fail(JwtFailure.MALFORMED_JWT, "expected 3 dot-separated parts")
        head_b64, payload_b64, sig_b64 = parts

        # 2. Header decode
        try:
            header = json.loads(_b64url_decode(head_b64))
            if not isinstance(header, dict):
                raise ValueError("header is not an object")
        except (ValueError, TypeError) as e:
            return _fail(JwtFailure.MALFORMED_JWT, f"bad header: {e}")

        # 3. alg == RS256 (before any RSA work: never verify an HS256 token)
        if header.get("alg") != "RS256":
            return _fail(JwtFailure.ALGORITHM_MISMATCH, str(header.get("alg")))

        # 4. kid present
        kid = header.get("kid")
        if not kid or not isinstance(kid, str):
            return _fail(JwtFailure.MALFORMED_JWT, "missing kid")
        if len(kid) > MAX_KID_LENGTH:
            return _fail(JwtFailure.MALFORMED_JWT, "kid too long")

        # 5. RS256 signature (re-fetch JWKS once on a kid miss, then reject)
        key_result = await self._jwks.get(kid)
        if key_result.is_ok() and key_result.ok is None:
            refreshed = await self._jwks.refresh_on_miss()
            if refreshed.is_err():
                return Result.failure(refreshed.err)  # type: ignore[arg-type]
            key_result = await self._jwks.get(kid)
        if key_result.is_err():
            return Result.failure(key_result.err)  # type: ignore[arg-type]
        key = key_result.ok
        if key is None:
            return _fail(JwtFailure.SIGNATURE_MISMATCH, f"unknown kid {kid}")
        try:
            signature = _b64url_decode_canonical(sig_b64)
        except (ValueError, TypeError):
            return _fail(JwtFailure.MALFORMED_JWT, "bad signature encoding")
        if not _verify_rs256(f"{head_b64}.{payload_b64}".encode("ascii", "ignore"), signature, key):
            return _fail(JwtFailure.SIGNATURE_MISMATCH)

        # 6. Payload decode
        try:
            claims = json.loads(_b64url_decode(payload_b64))
            if not isinstance(claims, dict):
                raise ValueError("payload is not an object")
        except (ValueError, TypeError) as e:
            return _fail(JwtFailure.MALFORMED_JWT, f"bad payload: {e}")

        # 7. exp present
        exp = claims.get("exp")
        if not isinstance(exp, (int, float)) or isinstance(exp, bool):
            return _fail(JwtFailure.MALFORMED_JWT, "Missing exp claim")

        # 8. exp > now
        now = self._clock()
        if not exp > now:
            return _fail(JwtFailure.TOKEN_EXPIRED, f"expired at {exp}")

        # 9. iat clock skew (absent: skip)
        iat = claims.get("iat")
        if isinstance(iat, (int, float)) and not isinstance(iat, bool) and iat > now + CLOCK_SKEW_SECONDS:
            return _fail(JwtFailure.CLOCK_SKEW_VIOLATION, f"iat {iat} is in the future")

        return Result.success(claims)


def _verify_rs256(signed: bytes, signature: bytes, key: JwkKey) -> bool:
    k = (key.n.bit_length() + 7) // 8
    if len(signature) != k or key.n <= 0:
        return False
    s = int.from_bytes(signature, "big")
    if s >= key.n:
        return False
    em = pow(s, key.e, key.n).to_bytes(k, "big")
    digest_info = _SHA256_DIGEST_INFO + hashlib.sha256(signed).digest()
    if k < len(digest_info) + 11:
        return False
    expected = b"\x00\x01" + b"\xff" * (k - len(digest_info) - 3) + b"\x00" + digest_info
    return hmac.compare_digest(em, expected)
