# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsChatSnapshots,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ModerationResource:
    """Public moderation endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_snapshot(
        self,
        *,
        chat_id: str,
        topic: str,
        namespace: str | None = None,
    ) -> Result[ModelsChatSnapshots]:
        """Retrieves a chat snapshot

        Get the chat snapshot

        Args:
            chat_id: Unique identifier of the chat.
            namespace: Game namespace
            topic: Unique identifier of the topic.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/public/namespaces/{namespace}/topic/{topic}/snapshot/{chatId}"
            )
            .with_bearer_token()
            .with_path_param("chatId", chat_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("topic", topic)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChatSnapshots.from_dict)


class AdminModerationResource:
    """Admin moderation endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_snapshot(
        self,
        *,
        chat_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsChatSnapshots]:
        """Retrieves a chat snapshot

        Get the chat snapshot

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [READ]

        Args:
            chat_id: Unique identifier of the chat.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/namespaces/{namespace}/snapshot/{chatId}"
            )
            .with_bearer_token()
            .with_path_param("chatId", chat_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsChatSnapshots.from_dict)

    async def delete_snapshot(
        self,
        *,
        chat_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a chat snapshot

        Delete the chat snapshot

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:TOPIC [DELETE]

        Args:
            chat_id: Unique identifier of the chat.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/v1/admin/namespaces/{namespace}/snapshot/{chatId}"
            )
            .with_bearer_token()
            .with_path_param("chatId", chat_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
