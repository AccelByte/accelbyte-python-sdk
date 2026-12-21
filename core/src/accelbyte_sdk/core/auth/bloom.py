# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Read-only view of the IAM revocation bloom filter."""

from __future__ import annotations

from collections.abc import Sequence

from accelbyte_sdk.core.auth.murmur3 import murmur3_sum128

_M64 = 0xFFFFFFFFFFFFFFFF
_I63 = 0x7FFFFFFFFFFFFFFF


class BloomFilter:
    """Bit ``i`` is word ``i >> 6``, bit ``i & 63`` (least significant first). The ``k``
    indexes come from murmur3 Sum128 (seed 0) over the raw token bytes, combined as the
    IAM server does (``combined`` is an int64: the sign bit is dropped before the modulo).

    ``m`` may be ``None`` (absent): then ``m = len(bits) * 64``. If present it must equal
    ``len(bits) * 64``. ``k`` must be 1..64 and ``bits`` non-empty unsigned 64-bit words.
    Raises ``ValueError`` on bad parameters.
    """

    def __init__(self, m: int | None, k: int, bits: Sequence[int]) -> None:
        if len(bits) == 0:
            raise ValueError("bloom filter: empty bits")
        if isinstance(k, bool) or not isinstance(k, int) or not 1 <= k <= 64:
            raise ValueError(f"bloom filter: k={k!r} out of range 1..64")
        for w in bits:
            if isinstance(w, bool) or not isinstance(w, int) or not 0 <= w <= _M64:
                raise ValueError("bloom filter: bits must be unsigned 64-bit integers")
        size = len(bits) * 64
        if m is not None and m != size:
            raise ValueError(f"bloom filter: m={m} does not equal len(bits)*64={size}")
        self._m = size
        self._k = k
        self._bits = list(bits)

    def might_contain(self, token: str) -> bool:
        """False positives possible, no false negatives."""
        h1, h2 = murmur3_sum128(token.encode("utf-8"))
        combined = h1
        for _ in range(self._k):
            idx = (combined & _I63) % self._m
            if not (self._bits[idx >> 6] >> (idx & 63)) & 1:
                return False
            combined = (combined + h2) & _M64
        return True
