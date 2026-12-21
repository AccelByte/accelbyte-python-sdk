# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import threading
from accelbyte_sdk.core.interfaces.token_storage import TokenStorage
from accelbyte_sdk.core.types.token_data import StoredTokenData


class InMemoryTokenStorage(TokenStorage):
    """Process-local token storage. This is the SDK default.

    Entries live in this instance's map only: nothing is written to disk and two
    instances do not share data. The map is guarded by a lock, so it is safe to
    call from several threads.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._data: dict[str, StoredTokenData] = {}

    async def save(self, key: str, data: StoredTokenData) -> None:
        with self._lock:
            self._data[key] = data

    async def load(self, key: str) -> StoredTokenData | None:
        with self._lock:
            return self._data.get(key)

    async def delete(self, key: str) -> None:
        with self._lock:
            self._data.pop(key, None)
