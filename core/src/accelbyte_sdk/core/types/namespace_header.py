# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import threading


class NamespaceHeader:
    """Per-instance, runtime-settable value of the ``Namespace`` request header.

    Holds the namespace of the latest stored token, or ``None`` to fall back to the configured
    namespace. Thread-safe. The login wrapper updates it from its token listener.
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
