# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.interfaces.token_storage import TokenStorage
from accelbyte_sdk.core.types.token_data import StoredTokenData


class NoOpTokenStorage(TokenStorage):
    async def save(self, key: str, data: StoredTokenData) -> None:
        pass

    async def load(self, key: str) -> StoredTokenData | None:
        return None

    async def delete(self, key: str) -> None:
        pass
