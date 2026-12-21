# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
from typing import Generic, TypeVar
from accelbyte_sdk.core.types.error_context import ErrorContext

T = TypeVar("T")


class AccelByteError(Exception):
    def __init__(self, context: ErrorContext) -> None:
        super().__init__(str(context))
        self.context = context


class Result(Generic[T]):
    def __init__(self, value: T | None, error: ErrorContext | None) -> None:
        self._value = value
        self._error = error

    @staticmethod
    def success(value: T) -> Result[T]:
        return Result(value, None)

    @staticmethod
    def failure(context: ErrorContext) -> Result[T]:
        return Result(None, context)

    def is_ok(self) -> bool:
        return self._error is None

    def is_err(self) -> bool:
        return self._error is not None

    def unwrap(self) -> T:
        if self._error is not None:
            raise AccelByteError(self._error)
        return self._value  # type: ignore[return-value]

    def unwrap_or(self, default: T) -> T:
        if self._error is not None:
            return default
        return self._value  # type: ignore[return-value]

    @property
    def ok(self) -> T | None:
        return self._value

    @property
    def err(self) -> ErrorContext | None:
        return self._error
