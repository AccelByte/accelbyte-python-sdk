# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import threading


class FlightIdHeader:
    """Per-instance, runtime-settable value of the ``x-flight-id`` request header.

    Holds the flight id set at runtime, or ``None`` to fall back to the configured ``flight_id``
    (``SdkOptions.flight_id``, which stays frozen). Thread-safe.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._value: str | None = None

    def set(self, value: str | None) -> None:
        with self._lock:
            self._value = value or None

    def get(self) -> str | None:
        with self._lock:
            return self._value
