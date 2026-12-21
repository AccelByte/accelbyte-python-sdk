# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelAppLogExportListItem:
    created_at: str
    downloaded_at: str | None = None
    end_time: str
    expires_at: str | None = None
    export_id: str
    message: str | None = None
    start_time: str
    status: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelAppLogExportListItem":
        return cls(
            created_at=d.get("createdAt"),
            downloaded_at=d.get("downloadedAt"),
            end_time=d.get("endTime"),
            expires_at=d.get("expiresAt"),
            export_id=d.get("exportId"),
            message=d.get("message"),
            start_time=d.get("startTime"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.downloaded_at is not None:
            out["downloadedAt"] = self.downloaded_at
        if self.end_time is not None:
            out["endTime"] = self.end_time
        if self.expires_at is not None:
            out["expiresAt"] = self.expires_at
        if self.export_id is not None:
            out["exportId"] = self.export_id
        if self.message is not None:
            out["message"] = self.message
        if self.start_time is not None:
            out["startTime"] = self.start_time
        if self.status is not None:
            out["status"] = self.status
        return out
