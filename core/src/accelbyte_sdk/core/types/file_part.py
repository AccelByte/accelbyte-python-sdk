# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import BinaryIO

#: Default cap on the bytes of one multipart request (file bytes plus text values).
DEFAULT_MAX_UPLOAD_BYTES = 64 * 1024 * 1024


def _limit_error(max_bytes: int) -> ValueError:
    return ValueError(f"file exceeds the upload limit of {max_bytes} bytes")


def _check_max(max_bytes: int) -> None:
    if max_bytes <= 0:
        raise ValueError("max_bytes must be greater than 0")


def _read_bounded(stream: BinaryIO, max_bytes: int) -> bytes:
    """Read to the end in a loop (raw streams return short reads), never more than max_bytes + 1 bytes."""
    chunks: list[bytes] = []
    total = 0
    while total <= max_bytes:
        chunk = stream.read(max_bytes + 1 - total)
        if not chunk:
            break
        chunks.append(bytes(chunk))
        total += len(chunk)
    if total > max_bytes:
        raise _limit_error(max_bytes)
    return b"".join(chunks)


@dataclass(frozen=True)
class FilePart:
    """One file of a multipart/form-data request, held fully in memory."""

    data: bytes = field(repr=False)
    file_name: str | None = None
    content_type: str | None = None

    @classmethod
    def from_bytes(cls, data: bytes, file_name: str | None = None,
                   content_type: str | None = None) -> "FilePart":
        return cls(bytes(data), file_name, content_type)

    @classmethod
    def from_path(cls, path: str | os.PathLike[str], content_type: str | None = None,
                  max_bytes: int = DEFAULT_MAX_UPLOAD_BYTES) -> "FilePart":
        """Read a file. The size is checked first, so an oversized file is never read."""
        _check_max(max_bytes)
        if os.path.getsize(path) > max_bytes:
            raise _limit_error(max_bytes)
        with open(path, "rb") as f:
            data = _read_bounded(f, max_bytes)  # also catches a file that grew while reading
        return cls(data, os.path.basename(os.fspath(path)), content_type)

    @classmethod
    def from_stream(cls, stream: BinaryIO, file_name: str | None = None,
                    content_type: str | None = None,
                    max_bytes: int = DEFAULT_MAX_UPLOAD_BYTES) -> "FilePart":
        """Read a binary stream to its end, at most ``max_bytes + 1`` bytes.

        Raises ``ValueError`` if the stream holds more than ``max_bytes``. The stream is not
        closed; the caller owns it.
        """
        _check_max(max_bytes)
        return cls(_read_bounded(stream, max_bytes), file_name, content_type)
