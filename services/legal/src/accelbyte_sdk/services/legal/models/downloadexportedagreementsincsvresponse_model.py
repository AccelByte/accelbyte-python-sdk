# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DownloadExportedAgreementsInCSVResponse:
    """Status and download URL for an exported agreements CSV file."""

    done: bool
    """Whether the export process has completed."""
    download_url: str | None = None
    """Download URL for the CSV file. Available only after the export process has completed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DownloadExportedAgreementsInCSVResponse":
        return cls(
            done=d.get("done"),
            download_url=d.get("downloadUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.done is not None:
            out["done"] = self.done
        if self.download_url is not None:
            out["downloadUrl"] = self.download_url
        return out
