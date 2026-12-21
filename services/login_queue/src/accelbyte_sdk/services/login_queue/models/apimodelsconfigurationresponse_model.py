# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsConfigurationResponse:
    """Login queue configuration currently applied to a namespace."""

    enabled: bool
    """Whether the namespace enforces the login queue."""
    max_concurrency: int
    """Upper limit on concurrent logged-in users."""
    max_login_rate: int
    """Upper limit on how many login attempts the queue can admit per second."""
    min_activation_period_in_second: int
    """Lower limit on how many seconds the queue stays active once enabled."""
    namespace: str
    """Namespace the login queue configuration belongs to."""
    player_polling_time_in_second: int
    """Interval in seconds that clients should wait before polling the queue again."""
    player_reconnect_grace_period_in_second: int
    """Grace period in seconds for a player to reconnect before losing queue progress."""
    queue_reconnect_grace_period_in_second: int
    """Grace period in seconds before the queue stops accepting a reconnecting ticket."""
    safety_margin_percentage: int
    """Percentage of capacity reserved as a safety margin when admitting new logins."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsConfigurationResponse":
        return cls(
            enabled=d.get("enabled"),
            max_concurrency=d.get("maxConcurrency"),
            max_login_rate=d.get("maxLoginRate"),
            min_activation_period_in_second=d.get("minActivationPeriodInSecond"),
            namespace=d.get("namespace"),
            player_polling_time_in_second=d.get("playerPollingTimeInSecond"),
            player_reconnect_grace_period_in_second=d.get(
                "playerReconnectGracePeriodInSecond"
            ),
            queue_reconnect_grace_period_in_second=d.get(
                "queueReconnectGracePeriodInSecond"
            ),
            safety_margin_percentage=d.get("safetyMarginPercentage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.max_concurrency is not None:
            out["maxConcurrency"] = self.max_concurrency
        if self.max_login_rate is not None:
            out["maxLoginRate"] = self.max_login_rate
        if self.min_activation_period_in_second is not None:
            out["minActivationPeriodInSecond"] = self.min_activation_period_in_second
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.player_polling_time_in_second is not None:
            out["playerPollingTimeInSecond"] = self.player_polling_time_in_second
        if self.player_reconnect_grace_period_in_second is not None:
            out[
                "playerReconnectGracePeriodInSecond"
            ] = self.player_reconnect_grace_period_in_second
        if self.queue_reconnect_grace_period_in_second is not None:
            out[
                "queueReconnectGracePeriodInSecond"
            ] = self.queue_reconnect_grace_period_in_second
        if self.safety_margin_percentage is not None:
            out["safetyMarginPercentage"] = self.safety_margin_percentage
        return out
