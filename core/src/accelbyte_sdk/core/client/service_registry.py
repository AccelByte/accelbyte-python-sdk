# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import inspect
from typing import Any, TypeVar

T = TypeVar("T")


class ServiceRegistry:
    def __init__(self) -> None:
        self._factories: dict[type, Any] = {}
        self._instances: dict[type, Any] = {}
        self._lock = asyncio.Lock()

    def register(self, service_type: type[T], factory) -> None:
        self._factories[service_type] = factory

    async def get(self, service_type: type[T], sdk: Any) -> T:
        if service_type in self._instances:
            return self._instances[service_type]
        async with self._lock:
            if service_type in self._instances:
                return self._instances[service_type]
            if service_type not in self._factories:
                raise KeyError(f"No factory registered for {service_type}")
            instance = self._factories[service_type](sdk)
            if inspect.iscoroutine(instance):
                instance.close()
                raise TypeError(
                    f"Factory for {service_type} is async. ServiceRegistry only supports synchronous factories."
                )
            self._instances[service_type] = instance
            return instance

    async def aclose(self) -> None:
        """Disconnect every created service that holds a connection (stops reconnect loops)."""
        for instance in list(self._instances.values()):
            disconnect = getattr(instance, "disconnect", None)
            if disconnect is None:
                continue
            try:
                await disconnect()
            except Exception:
                pass
