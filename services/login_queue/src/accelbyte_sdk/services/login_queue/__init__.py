# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .queue import (
    AdminQueueResource,
    QueueResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LoginQueueAdmin:
    """Admin LOGIN QUEUE endpoints, reached through ``login_queue.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def queue(self) -> AdminQueueResource:
        return AdminQueueResource(self._sdk)


class LoginQueue:
    """LOGIN QUEUE service. Create one with ``LoginQueue(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> LoginQueueAdmin:
        return LoginQueueAdmin(self._sdk)

    @cached_property
    def queue(self) -> QueueResource:
        return QueueResource(self._sdk)


__all__ = ["LoginQueue", "LoginQueueAdmin"]
