# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from datetime import datetime, timezone
from accelbyte_sdk.core.interfaces.server_time_clock import ServerTimeClock


class NoOpServerTimeClock(ServerTimeClock):
    """Explicit opt-out: always the local UTC clock; never syncs."""

    def now(self) -> datetime:
        return datetime.now(timezone.utc)

    async def sync(self) -> datetime:
        return self.now()

    def is_synced(self) -> bool:
        return False

    def last_synced_at(self) -> datetime | None:
        return None
