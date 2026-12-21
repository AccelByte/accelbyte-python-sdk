# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.core.auth.bloom import BloomFilter
from accelbyte_sdk.core.auth.murmur3 import murmur3_sum128

from . import fixtures_support as fx

FX = fx.load()


@pytest.mark.parametrize("v", FX["murmur3Vectors"], ids=lambda v: v["input"][:20] or "empty")
def test_murmur3_vectors(v):
    h1, h2 = murmur3_sum128(v["input"].encode("utf-8"))
    assert (f"{h1:016x}", f"{h2:016x}") == (v["h1"], v["h2"])


@pytest.mark.parametrize("v", FX["bloomVectors"], ids=lambda v: v["name"])
def test_bloom_vectors(v):
    f = BloomFilter(v.get("m"), v["k"], v["bits"])
    for tok in v["insertedTokens"]:
        assert f.might_contain(tok), tok[:40]
    for p in v["probes"]:
        assert f.might_contain(p["token"]) == p["expected"], p["token"][:40]


@pytest.mark.parametrize("v", FX["bloomInvalid"], ids=lambda v: v["name"])
def test_bloom_rejects_bad_parameters(v):
    with pytest.raises(ValueError):
        BloomFilter(v.get("m"), v["k"], v["bits"])


def test_bloom_rejects_empty_bits_and_out_of_range_words():
    with pytest.raises(ValueError):
        BloomFilter(None, 13, [])
    with pytest.raises(ValueError):
        BloomFilter(None, 13, [1 << 64])
    with pytest.raises(ValueError):
        BloomFilter(None, 13, [-1])
