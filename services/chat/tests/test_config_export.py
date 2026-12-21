# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.services.chat import Chat

# Shape of the live dev response (2026-10-01): one object, not an array.
_EXPORT = {
    "namespace": "ns",
    "chatRateLimitBurst": 10,
    "chatRateLimitDuration": 1000000000,
    "concurrentUsersLimit": 100,
    "generalRateLimitBurst": 10,
    "generalRateLimitDuration": 1000000000,
    "enableManualTopicCreation": False,
}


async def test_export_returns_single_config(fake_sdk):
    sdk = await fake_sdk(_EXPORT)

    r = await Chat(sdk).admin.config.export(namespace="ns")

    assert r.is_ok(), r.err
    assert r.ok.namespace == "ns"
    assert r.ok.chat_rate_limit_duration == 1000000000
    await sdk.close()
