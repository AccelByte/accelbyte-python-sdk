# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol


class DeviceIdProvider(Protocol):
    @abstractmethod
    def get_device_id(self) -> str: ...
