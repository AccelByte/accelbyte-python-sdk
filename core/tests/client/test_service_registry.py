# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import pytest
from accelbyte_sdk.core.client.service_registry import ServiceRegistry


class FakeService:
    def __init__(self, sdk) -> None:
        self.sdk = sdk


async def test_registry_lazy_singleton():
    reg = ServiceRegistry()
    sdk_stub = object()
    reg.register(FakeService, lambda sdk: FakeService(sdk))
    svc1 = await reg.get(FakeService, sdk_stub)
    svc2 = await reg.get(FakeService, sdk_stub)
    assert svc1 is svc2


async def test_registry_not_found_raises():
    reg = ServiceRegistry()
    with pytest.raises(KeyError):
        await reg.get(FakeService, object())


async def test_registry_concurrent_get_calls_factory_once():
    call_count = 0

    def counting_factory(sdk):
        nonlocal call_count
        call_count += 1
        return FakeService(sdk)

    reg = ServiceRegistry()
    sdk_stub = object()
    reg.register(FakeService, counting_factory)
    results = await asyncio.gather(*[reg.get(FakeService, sdk_stub) for _ in range(20)])
    assert call_count == 1
    assert all(r is results[0] for r in results)


async def test_registry_multiple_types():
    class OtherService:
        def __init__(self, sdk): self.sdk = sdk
    reg = ServiceRegistry()
    sdk_stub = object()
    reg.register(FakeService, lambda sdk: FakeService(sdk))
    reg.register(OtherService, lambda sdk: OtherService(sdk))
    svc = await reg.get(FakeService, sdk_stub)
    other = await reg.get(OtherService, sdk_stub)
    assert isinstance(svc, FakeService)
    assert isinstance(other, OtherService)
